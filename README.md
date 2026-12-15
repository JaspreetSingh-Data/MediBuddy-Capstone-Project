# 🏥 MediBuddy – Medical Insurance Charges Prediction

## Project Overview

MediBuddy is a Machine Learning-based application that predicts estimated medical insurance charges based on customer information.

The project uses Exploratory Data Analysis (EDA), regression algorithms, model evaluation, and hyperparameter tuning to identify a suitable prediction model.

A Streamlit web application provides an interactive interface for generating predictions.

## Objectives

- Analyse medical insurance data.
- Identify factors associated with insurance charges.
- Perform data cleaning and exploratory data analysis.
- Train and compare multiple regression models.
- Evaluate models using MAE, MSE, RMSE, and R².
- Develop an interactive insurance prediction application.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib
- Jupyter Notebook

## Machine Learning Models

The following models were evaluated:

1. Linear Regression
2. Random Forest Regressor
3. Tuned Random Forest
4. Gradient Boosting Regressor
5. Tuned Gradient Boosting
6. XGBoost Regressor
7. Tuned XGBoost

## Model Performance

| Model | MAE (₹) | RMSE (₹) | R² |
|---|---:|---:|---:|
| Linear Regression | 4205.28 | 6177.60 | 0.7314 |
| Random Forest | 2639.61 | 4767.56 | 0.8400 |
| Tuned Random Forest | 2484.44 | 4507.51 | 0.8570 |
| Gradient Boosting | 2393.65 | 4455.24 | 0.8603 |
| Tuned Gradient Boosting | 2436.87 | 4478.11 | 0.8589 |
| XGBoost | 2391.34 | 4464.86 | 0.8597 |
| Tuned XGBoost | 2446.18 | 4499.92 | 0.8575 |

**Selected Model:** Gradient Boosting Regressor.

The selected model achieved an R² score of 0.8603 on the test dataset.

## Key Findings

- Smoking status was the most important feature in the selected model.
- BMI and age also contributed to predictions.
- Insurance charges varied across geographical regions.
- The analysis identified differences in average charges across customer groups.

## Project Structure

```text
MediBuddy_Capstone_Project/
│
├── app.py
├── MediBuddy.ipynb
├── gradient_boosting_model.pkl
├── requirements.txt
├── README.md
├── .gitignore
├── Dataset/
└── screenshots/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/JaspreetSingh-Data/MediBuddy-Capstone-Project.git
```

### 2. Open the project folder

```bash
cd MediBuddy_Capstone_Project
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Application Features

- Customer age input
- Gender selection
- BMI input
- Number of children
- Smoking status
- Region selection
- Estimated insurance charges

## Future Scope

- Add prediction history.
- Improve model performance using larger datasets.
- Deploy the application online.
- Add further model monitoring and fairness evaluation.

## Disclaimer

This application provides machine learning-based estimates for educational and demonstration purposes. Predictions are not official insurance quotations or underwriting decisions.

## Author

**Name:** Jaspreet Singh
**Project:** MediBuddy Capstone Project  
**Domain:** Machine Learning and Data Science


<<<<<<< HEAD =======


## Application Screenshots

### 1. Home Page
![MediBuddy Home Page](screenshots/home.png)

### 2. Insurance Prediction Form
![Prediction Form](screenshots/prediction_form.png)

### 3. Prediction Result
![Prediction Result](screenshots/prediction_result.png)
>>>>>>> f937300 (Add application screenshots and improve README)
