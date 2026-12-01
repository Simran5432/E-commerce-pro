# 🛍️ ShopSense – E-Commerce Customer Behaviour Prediction System

**ShopSense** is a machine learning-based web application designed to analyse e-commerce customer behaviour and predict whether a customer is likely to make a purchase.

The system uses customer browsing activity, session details, product information, and shopping behaviour to generate purchase predictions. It also provides interactive visualisations and analytical insights to help understand customer purchasing patterns.

## 🎯 Project Objective

The main objective of ShopSense is to understand customer behaviour in an e-commerce environment and use machine learning techniques to predict purchase decisions.

It aims to help businesses gain insights into customer activity, identify purchasing patterns, and make data-driven decisions.

## ✨ Key Features

- **Customer Behaviour Analysis:** Analyse customer sessions and shopping activities.
- **Interactive Dashboard:** View important statistics and customer behaviour insights.
- **Data Visualisation:** Explore graphs and charts representing purchasing patterns.
- **Purchase Prediction:** Predict whether a customer is likely to purchase a product.
- **Model Performance Analysis:** Compare machine learning models using evaluation metrics.
- **User-Friendly Interface:** Access project features through a Streamlit web application.

## 🧠 Machine Learning Models

The following machine learning algorithms were implemented and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

Logistic Regression was selected as the final model based on its F1-score among the evaluated models.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Frontend / Web Framework:** Streamlit
- **Data Analysis:** Pandas, NumPy
- **Data Visualisation:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Saving:** Pickle
- **Version Control:** Git and GitHub

## 📊 Dataset

The project uses the **Indian E-commerce Customer Behaviour and Purchase Dataset**.

- Total Records: 25,000
- Total Features: 29
- The dataset contains information related to customer sessions, browsing behaviour, product details, discounts, and purchase activity.

The dataset is used for data preprocessing, exploratory data analysis, feature engineering, model training, and purchase prediction.

## ⚙️ Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Data Visualisation
6. Model Training and Evaluation
7. Model Selection and Saving
8. Streamlit Web Application Development
9. Purchase Prediction

## 📁 Project Structure

```text
E-commerce-pro/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── Ecommerce.csv
│
├── models/
│   └── purchase_prediction_model.pkl
│
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

Follow these steps to run ShopSense on your local system.

**1. Clone the repository**

```bash
git clone https://github.com/Simran5432/E-commerce-pro.git
```

**2. Navigate to the project folder**

```bash
cd E-commerce-pro
```

**3. Create a virtual environment (recommended)**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

For Windows:

```bash
.venv\Scripts\activate
```

**5. Install the required libraries**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app.py
```

## 🌐 Live Demo

Explore the ShopSense application here:

🔗 **[Visit ShopSense](https://e-commerceprediction.streamlit.app/)**

## 🔮 Future Scope

- Improve prediction accuracy through further model optimisation.
- Integrate additional customer behaviour features.
- Explore personalised product recommendations.
- Deploy the application for wider accessibility.
- Enhance analytics for better business decision-making.

## 👩‍💻 Developed By

**Simranpreet Kaur**  
B.Tech – Computer Science and Engineering  
Guru Nanak Dev Engineering College, Ludhiana

**Project:** ShopSense – E-Commerce Customer Behaviour Prediction System  
**Domain:** Data Science

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.
