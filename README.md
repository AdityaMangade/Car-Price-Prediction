# 🚗 Car Price Prediction

A **Machine Learning-based Car Price Prediction** project that predicts the estimated price of a car based on important vehicle features such as engine size, horsepower, curb weight, car width, city mileage, and highway mileage.

The project includes a **Streamlit web application** where users can enter car specifications and get an estimated price instantly. The application also provides data visualizations and feature importance analysis.

---

## 📌 Project Overview

The objective of this project is to build a regression model that can predict car prices using vehicle specifications.

The dataset contains **205 car records and 26 columns**, including technical specifications and the target variable `price`.

After comparing different machine learning algorithms, **Random Forest Regressor** performed the best among the tested models.

---

## 🎯 Features Used

The model uses the following 6 features:

* 🔧 Engine Size
* ⚡ Horsepower
* ⚖️ Curb Weight
* 📏 Car Width
* ⛽ City MPG
* 🛣️ Highway MPG

These six features were specifically selected for model training.

---

## 🤖 Machine Learning Models

The following regression algorithms were trained and evaluated:

| Model                       |   R² Score |        RMSE |
| --------------------------- | ---------: | ----------: |
| Linear Regression           |     0.8136 |     3835.66 |
| Ridge Regression            |     0.8137 |     3835.35 |
| Decision Tree Regressor     |     0.8843 |     3021.95 |
| KNN Regressor               |     0.7440 |     4495.17 |
| **Random Forest Regressor** | **0.9561** | **1861.01** |

## Random Forest achieved the highest R² score and the lowest RMSE among the tested models.

## 🌐 Streamlit Web Application

The project includes an interactive **Streamlit** application.

Users can enter:

* Engine Size
* Horsepower
* Curb Weight
* Car Width
* City MPG
* Highway MPG

and click **"Predict Price"** to receive the estimated car price.

### 📊 Visualizations

The application also displays:

1. **Price Distribution**
2. **Engine Size vs Price**
3. **Feature Importance**

These visualizations help understand the dataset and the factors influencing the prediction.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **Scikit-learn**
* **Streamlit**
* **Pickle**
* **Jupyter Notebook**

---

## 📂 Project Structure

```text
Car-Price-Prediction/
│
├── app.py
├── Car prize prediction.ipynb
├── CarPrice_Assignment.csv
├── model.pkl
├── requirements.txt
└── README.md
```

> Make sure `model.pkl` and `CarPrice_Assignment.csv` are present in the same project folder because the Streamlit application loads both files directly.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Car-Price-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Car-Price-Prediction
```

### 3. Install required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📋 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
numpy
pandas
scikit-learn
matplotlib
seaborn
```

---

## 🔄 Project Workflow

```text
Car Dataset
     ↓
Data Exploration
     ↓
Feature Selection
     ↓
Train-Test Split
     ↓
Train Multiple Regression Models
     ↓
Model Evaluation
     ↓
Select Random Forest
     ↓
Save Trained Model
     ↓
Streamlit Web Application
     ↓
Car Price Prediction
```

The notebook uses an **80/20 train-test split with random_state=42** for model evaluation.

---

## 📈 Key Results

The **Random Forest Regressor** achieved:

* **R² Score:** 0.9561
* **RMSE:** 1861.01

This was the best performance among the models tested in the project.

---

## 💡 Key Learning

Through this project, I learned how to:

* Perform exploratory data analysis
* Select relevant features
* Split data into training and testing sets
* Build regression models
* Compare machine learning algorithms
* Evaluate models using R² and RMSE
* Save a trained machine learning model
* Build an interactive ML application using Streamlit
* Create data visualizations
* Display feature importance

---

## 🚀 Future Improvements

Possible improvements include:

* Hyperparameter tuning of Random Forest
* Cross-validation
* Adding more relevant features
* Improving prediction accuracy
* Adding more interactive visualizations
* Deploying the Streamlit application online
* Adding a better UI/UX
* Adding model comparison charts

---

## 👨‍💻 Author

**Aditya Mangade**

BTech Computer Science Student
Interested in **Data Analytics, Machine Learning, Python, SQL, Power BI and Data Visualization**.

---

## ⭐ If you Like This Project

If you find this project useful, consider giving the repository a ⭐ on GitHub!
