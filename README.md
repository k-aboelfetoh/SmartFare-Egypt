# 🚕 SmartFare Egypt – Intelligent Ride Fare Estimator

SmartFare Egypt is a **machine learning-powered** application that predicts ride-hailing fares in Egypt and compares prices between **Uber**, **Careem**, and **InDrive**.  

The project uses **synthetic ride data** and machine learning models to estimate fares based on trip **distance**, **duration**, **peak hours**, and **vehicle type**. It helps users make cost-effective ride choices by showing real-time fare comparisons.  
⚠️ **Note:** Since the dataset is synthetic, the results will differ from actual fares provided by the companies in real-time.

---

## 🌟 Features

- **Ride fare prediction** using ML models  
- **Provider comparison** (Uber, Careem, InDrive)  
- Considers **distance, duration, and peak hours**  
- Detailed **EDA report** with insights on data trends  
- Visual comparison of model performance  
- Prepared for deployment with **Streamlit** interface

---

## 🛠 Tools & Technologies Used

- **Python** – Main programming language  
- **Pandas** – Data manipulation  
- **NumPy** – Numerical operations  
- **Matplotlib** & **Seaborn** – Data visualization  
- **Scikit-learn** – Machine learning models  
- **XGBoost** – Gradient boosting model  
- **ydata_profiling** – Automated EDA report  
- **Joblib** – Model saving/loading  
- **Streamlit** – Web application framework  
- **ChatGPT** – Assisted in project documentation

---

## 📂 Project Structure

```
smartfare-egypt/
├── app.py                    # Streamlit main app
├── model.pkl                 # Trained ML model (Random Forest)
├── egypt_eda_report.html     # EDA analysis report
├── assets/                   # Project images
│   ├── mae_comparison.png
│   ├── r2_score_comparison.png
│   └── demo_streamlit.webm
├── requirements.txt          # Python dependencies
├── notebooks/                # Jupyter notebooks for model development
│   └── model_development.ipynb
└── README.md
```

---

## 🚀 How to Run

1. **Clone the repository:**
```bash
git clone https://github.com/k-aboelfetoh/SmartFare-egypt.git
cd SmartFare-egypt
```

2. **Create and activate a virtual environment:**
```bash
python -m venv venv
# On Windows
venv\Scriptsctivate
# On Mac/Linux
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the application:**
```bash
streamlit run app.py
```

---

## 🧪 Model Development

All training and testing steps are documented in `notebooks/model_development.ipynb`.

We tested **4 machine learning models**:

| Model             | MAE        | R² Score    |
| ----------------- | ---------- | ----------- |
| Random Forest     | **0.0136** | **0.99999** |
| Decision Tree     | 0.0330     | 0.99998     |
| Linear Regression | 0.0717     | 0.99992     |
| XGBoost           | 0.1344     | 0.99989     |

The **Random Forest** model was selected due to its superior performance.

---

## 📊 Model Performance Visualizations

#### MAE Comparison
![MAE Comparison](assets/mae_comparison.png)

#### R² Score Comparison
![R² Score Comparison](assets/r2_score_comparison.png)

---

## 📱 UI Highlights

The app is built with **Streamlit**, providing a clean and interactive user interface.

**Live Demo Preview**
![Streamlit Demo](assets/demo_streamlit.gif)

---

## ✅ Conclusion

* The **Random Forest** model achieved the best performance in predicting ride fares.
* The workflow can easily be extended to **real-time API data** for even better accuracy.
* The project is deployment-ready and can help users save money on rides in Egypt.

---

## 🔗 Useful Links

* [Streamlit Documentation](https://docs.streamlit.io)  
* [Scikit-learn Documentation](https://scikit-learn.org/stable/)  
* [Geopy Documentation](https://geopy.readthedocs.io)

---

## 📬 Contact

For custom reports or dashboard solutions, feel free to contact me on [GitHub](https://github.com/k-aboeletoh) or via email at **kareemkhaled758@gmail.com**.
