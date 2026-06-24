# ❤️ Heart Disease Prediction System

## 📌 Project Overview

The Heart Disease Prediction System is a Machine Learning web application developed using Python, Scikit-Learn, and Streamlit. The application predicts whether a person is at high risk or low risk of heart disease based on various medical parameters provided by the user.

This project demonstrates the complete Machine Learning workflow, including data preprocessing, feature engineering, model training, feature scaling, and deployment using Streamlit.

---

## 🚀 Live Features

✅ User-friendly Streamlit Interface

✅ Real-time Heart Disease Risk Prediction

✅ Logistic Regression Machine Learning Model

✅ Data Preprocessing and Feature Scaling

✅ One-Hot Encoding for Categorical Features

✅ Instant Prediction Results

✅ Easy-to-use Healthcare Prediction Tool

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Libraries & Frameworks
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Streamlit

### Machine Learning Algorithm
- Logistic Regression

---

## 📊 Input Parameters

The model predicts heart disease risk using the following medical attributes:

| Feature | Description |
|----------|-------------|
| Age | Age of the patient |
| Sex | Male (M) or Female (F) |
| Chest Pain Type | ATA, NAP, TA, ASY |
| Resting Blood Pressure | Blood pressure measured at rest |
| Cholesterol | Serum cholesterol level |
| Fasting Blood Sugar | Whether fasting blood sugar is greater than 120 mg/dL |
| Maximum Heart Rate | Maximum heart rate achieved |
| Exercise Induced Angina | Presence of exercise-induced chest pain |
| Oldpeak | ST depression induced by exercise |
| ST Slope | Slope of peak exercise ST segment |
| Resting ECG | Resting electrocardiogram results |

---

## ⚙️ Working Process

### Step 1: User Input
The user enters health-related information through the Streamlit web interface.

### Step 2: Data Conversion
The entered information is converted into a Pandas DataFrame.

### Step 3: Feature Encoding
Categorical features are converted into numerical format using One-Hot Encoding.

### Step 4: Feature Alignment
Input features are aligned with the columns used during model training.

### Step 5: Data Scaling
The trained scaler standardizes the input data.

### Step 6: Prediction
The Logistic Regression model predicts the risk level.

### Step 7: Result Display
The application displays one of the following results:

- ⚠️ High Risk of Heart Disease
- ✅ Low Risk of Heart Disease

---

## 📂 Project Structure

```text
Heart-Disease-Prediction/
│
├── disease_prediction.py
├── LogisticRegression.pkl
├── scaler.pkl
├── columns.pkl
├── README.md
├── requirements.txt
│
└── Dataset (Optional)
```

---

## 📥 Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/heart-disease-prediction.git
```

### 2️⃣ Move into Project Directory

```bash
cd heart-disease-prediction
```

### 3️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Streamlit Application

```bash
streamlit run disease_prediction.py
```

---

## 📋 Requirements

Create a file named **requirements.txt** and add:

```txt
streamlit
pandas
numpy
scikit-learn
joblib
```

---

## 🧠 Machine Learning Model

### Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm used for classification tasks. It predicts the probability of a binary outcome and is widely used in healthcare prediction systems due to its simplicity and effectiveness.

### Why Logistic Regression?

- Fast Training
- Easy Interpretation
- High Accuracy for Binary Classification
- Suitable for Medical Prediction Problems

---

## 🎯 Prediction Output

The model provides the following predictions:

### High Risk

If the predicted value is 1:

```text
⚠️ High Risk of Heart Disease
```

### Low Risk

If the predicted value is 0:

```text
✅ Low Risk of Heart Disease
```

## 🔮 Future Improvements

- Add more advanced Machine Learning algorithms
- Improve prediction accuracy
- Add visualization dashboards
- Deploy using Streamlit Cloud
- Add patient history tracking
- Integrate real-time healthcare data

---

## 📚 Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Data Preprocessing
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Logistic Regression
- Model Deployment
- Streamlit Development
- Machine Learning Workflow

---

## 👨‍💻 Author

### Sarthak Chaturvedi

