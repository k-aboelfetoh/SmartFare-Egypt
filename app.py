import streamlit as st
import numpy as np
import joblib
import datetime
from geopy.geocoders import Nominatim
import requests
import polyline
from streamlit_folium import st_folium
import folium
from folium.plugins import Geocoder, MousePosition, AntPath

# --- 1. CONFIGURATION & SETUP ---

@st.cache_resource
def load_model():
    """Loads the pre-trained model from file"""
    try:
        return joblib.load("model.pkl")
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

model = load_model()

st.set_page_config(
    page_title="SmartFare Egypt",
    layout="wide",
    page_icon="🚖",
    initial_sidebar_state="expanded"
)

# --- 2. DARK MODE COMPATIBLE STYLING ---

st.markdown("""
<style>
    /* Base colors that work in both light and dark modes */
    :root {
        --primary: #4A6FA5;
        --secondary: #6B8CBE;
        --success: #50C878;
        --text: #333333;
        --light-text: #FFFFFF;
    }
    
    /* Light mode specific */
    [data-theme="light"] {
        --background: #F5F7FA;
        --card-bg: #FFFFFF;
        --border: #E1E5EB;
        --text-color: var(--text);
    }
    
    /* Dark mode specific */
    [data-theme="dark"] {
        --background: #0E1117;
        --card-bg: #1E1E1E;
        --border: #444444;
        --text-color: var(--light-text);
    }
    
    .stApp {
        background-color: var(--background);
    }
    
    .info-card {
        background: var(--card-bg);
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
        border: 1px solid var(--border);
        color: var(--text-color);
    }
    
    .best-option {
        border-left: 4px solid var(--success);
        background-color: rgba(80, 200, 120, 0.1);
    }
    
    .stButton>button {
        background-color: var(--primary);
        color: white;
        border-radius: 8px;
        font-weight: 500;
    }
    
    .stButton>button:hover {
        background-color: var(--secondary);
        color: white;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-color);
    }
    
    /* Map container styling */
    .map-container {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid var(--border);
    }
</style>
""", unsafe_allow_html=True)

# --- 3. SESSION STATE & HELPER FUNCTIONS ---

if 'start_coords' not in st.session_state: st.session_state.start_coords = None
if 'end_coords' not in st.session_state: st.session_state.end_coords = None
if 'start_address' not in st.session_state: st.session_state.start_address = ""
if 'end_address' not in st.session_state: st.session_state.end_address = ""
if 'route_info' not in st.session_state: st.session_state.route_info = None
if 'calculating' not in st.session_state: st.session_state.calculating = False

geolocator = Nominatim(user_agent="smartfare-egypt")

def get_address_from_coords(coords):
    try:
        location = geolocator.reverse(f"{coords[0]}, {coords[1]}", exactly_one=True, language='en', timeout=10)
        return location.address if location else "Address not found"
    except Exception: 
        return "Address lookup failed"

def get_route_info(start_coords, end_coords):
    try:
        url = f"http://router.project-osrm.org/route/v1/driving/{start_coords[1]},{start_coords[0]};{end_coords[1]},{end_coords[0]}?overview=full&geometries=polyline"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get('code') == 'Ok':
            route = data['routes'][0]
            return {
                "polyline": route['geometry'],
                "distance_km": route['distance'] / 1000,
                "duration_min": route['duration'] / 60
            }
        return None
    except requests.RequestException: 
        return None

# --- 4. SIDEBAR ---

with st.sidebar:
    st.markdown("### 🚖 SmartFare Settings")
    
    with st.expander("🚗 Vehicle Options"):
        vehicle_type = st.selectbox("Vehicle Type", ["Economy", "Comfort", "Premium"])
    
    with st.expander("🕒 Time & Date"):
        trip_date = st.date_input("Date", datetime.date.today())
        trip_time = st.time_input("Time", datetime.datetime.now().time())
    
    with st.expander("🚦 Traffic Conditions"):
        traffic_level = st.select_slider("Traffic Level", ["Light", "Moderate", "Heavy"], value="Moderate")
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    SmartFare predicts ride-sharing fares in Egypt using machine learning.
    - Click on map to set locations
    - Compare prices across providers
    - Get the best deal
    """)

# --- 5. MAIN PAGE LAYOUT ---

st.title("🚖 SmartFare Egypt")
st.markdown("Predict ride-sharing fares across different providers in Egypt.")

col1, col2 = st.columns([1, 2], gap="large")

# --- 6. LEFT COLUMN (INPUTS & RESULTS) ---

with col1:
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown("### 📍 Trip Details")
    
    start_location = st.text_input("Pickup Location", st.session_state.start_address, 
                                 placeholder="Search or click on the map")
    end_location = st.text_input("Destination", st.session_state.end_address, 
                               placeholder="Search or click on the map")
    
    if start_location != st.session_state.start_address: 
        st.session_state.start_address = start_location
    if end_location != st.session_state.end_address: 
        st.session_state.end_address = end_location
    
    if st.button("Calculate Fare", disabled=st.session_state.calculating, 
                use_container_width=True, type="primary"):
        if st.session_state.start_coords and st.session_state.end_coords:
            st.session_state.calculating = True
            st.rerun()
        else:
            st.error("Please select both pickup and destination locations")
    
    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.calculating:
        with st.spinner("Calculating route and fares..."):
            st.session_state.route_info = get_route_info(
                st.session_state.start_coords, 
                st.session_state.end_coords
            )
            st.session_state.calculating = False
            st.rerun()

    if st.session_state.route_info:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### 💰 Fare Estimates")
        
        if model:
            hour = trip_time.hour
            is_peak = 1 if traffic_level == "Heavy" else 0
            input_data = np.array([[
                st.session_state.route_info['distance_km'], 
                st.session_state.route_info['duration_min'], 
                hour, 
                is_peak
            ]])
            
            base_prediction = model.predict(input_data)[0]
            vehicle_multipliers = {"Economy": 1.0, "Comfort": 1.25, "Premium": 1.6}
            base_prediction *= vehicle_multipliers[vehicle_type]
            
            company_multipliers = {
                "UberX": 1.0, 
                "Careem Go": 1.05, 
                "InDrive": 0.85
            }
            
            fare_results = {comp: round(base_prediction * mult, 2) 
                          for comp, mult in company_multipliers.items()}
            
            cheapest = min(fare_results, key=fare_results.get)
            
            for company, fare in fare_results.items():
                is_best = "best-option" if company == cheapest else ""
                st.markdown(f"""
                <div class="{is_best}" style="padding: 12px; margin-bottom: 8px; border-radius: 6px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <b>{company}</b>
                        <span style="font-size: 1.1em; color: var(--primary);">EGP {fare}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("Model not loaded - cannot calculate fares")
        
        st.markdown('</div>', unsafe_allow_html=True)

# --- 7. RIGHT COLUMN (MAP & INFO) ---

with col2:
    # Create map with appropriate tiles for light/dark mode
    if st._config.get_option("theme.base") == "dark":
        tiles = "CartoDB dark_matter"
        attr = "© CartoDB"
    else:
        tiles = "OpenStreetMap"
        attr = "© OpenStreetMap contributors"
    
    m = folium.Map(location=[30.0444, 31.2357], zoom_start=11, tiles=tiles, attr=attr)
    
    Geocoder(position="topleft").add_to(m)
    MousePosition(position="bottomleft").add_to(m)
    
    if st.session_state.start_coords: 
        folium.Marker(
            st.session_state.start_coords, 
            popup="Pickup", 
            icon=folium.Icon(color="green", icon="map-marker")
        ).add_to(m)
    
    if st.session_state.end_coords: 
        folium.Marker(
            st.session_state.end_coords, 
            popup="Destination", 
            icon=folium.Icon(color="red", icon="map-marker")
        ).add_to(m)

    if st.session_state.route_info and st.session_state.route_info.get("polyline"):
        route_coords = polyline.decode(st.session_state.route_info['polyline'])
        folium.PolyLine(
            route_coords, 
            color="#4A6FA5", 
            weight=3, 
            opacity=0.8
        ).add_to(m)
        m.fit_bounds(folium.PolyLine(route_coords).get_bounds())

    # Wrap map in container for better styling
    st.markdown('<div class="map-container">', unsafe_allow_html=True)
    map_data = st_folium(m, width='100%', height=500, key="map")
    st.markdown('</div>', unsafe_allow_html=True)

    if map_data and map_data.get("last_clicked"):
        clicked_coords = (map_data["last_clicked"]["lat"], map_data["last_clicked"]["lng"])
        clicked_address = get_address_from_coords(clicked_coords)
        
        if not st.session_state.start_coords or (st.session_state.start_coords and st.session_state.end_coords):
            st.session_state.start_coords = clicked_coords
            st.session_state.start_address = clicked_address
            st.session_state.end_coords = None
            st.session_state.end_address = ""
            st.session_state.route_info = None
        else:
            st.session_state.end_coords = clicked_coords
            st.session_state.end_address = clicked_address
        
        st.rerun()

    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    
    if st.session_state.route_info:
        st.markdown("### 📊 Trip Summary")
        col1, col2 = st.columns(2)
        col1.metric("Distance", f"{st.session_state.route_info['distance_km']:.1f} km")
        col2.metric("Duration", f"{st.session_state.route_info['duration_min']:.0f} min")
        
        if traffic_level == "Heavy":
            st.warning("Prices may be higher due to heavy traffic")
        elif st.session_state.route_info['distance_km'] > 20:
            st.info("Economy options usually provide best value for long trips")
    else:
        st.markdown("### ℹ️ How to Use")
        st.markdown("""
        1. Click on the map to set pickup location
        2. Click again to set destination
        3. Adjust trip settings in the sidebar
        4. Click 'Calculate Fare' to see estimates
        """)
    
    st.markdown('</div>', unsafe_allow_html=True)