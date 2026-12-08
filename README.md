
# Water Quality Prediction and Analysis using Machine Learning

## 1. Project Overview

This project uses machine learning techniques to predict water potability
based on physicochemical properties of water.

The objective is to develop a model that classifies water samples as
potable (1) or non-potable (0).

## 2. Dataset

- Dataset: Water Potability Dataset
- Total observations: 3,276
- Input features: 9
- Target variable: Potability

### Input Features

1. pH
2. Hardness
3. Solids
4. Chloramines
5. Sulfate
6. Conductivity
7. Organic Carbon
8. Trihalomethanes
9. Turbidity

## 3. Technologies Used

- Python
- Google Colab
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 4. Machine Learning Workflow

1. Dataset loading and inspection
2. Exploratory Data Analysis (EDA)
3. Missing-value analysis and preprocessing
4. Data visualization
5. Train-test splitting
6. Model training
7. Hyperparameter tuning
8. Model evaluation
9. Feature importance analysis
10. Prediction using the trained model

## 5. Models Implemented

- Logistic Regression
- Decision Tree
- Random Forest

The final selected model is a tuned Random Forest classifier.

## 6. Model Evaluation

The final model was evaluated using:

| Metric | Score |
|---|---:|
| Accuracy | 53.20% |
| Precision | 44.59% |
| Recall | 82.03% |
| F1-Score | 57.77% |
| ROC-AUC | 66.89% |
| PR-AUC | 60.48% |

The classification threshold used for the final evaluation was 0.30.

## 7. Project Structure

- dataset/ - Original dataset
- notebooks/ - Jupyter notebook
- models/ - Saved machine learning model
- results/ - Processed data and evaluation reports
- visualizations/ - Generated charts
- predictorapp.py - Streamlit application

## 8. How to Run the Application

Install the required packages:

pip install streamlit pandas numpy scikit-learn joblib

Run the application:

streamlit run predictorapp.py

Ensure that the trained model is available in the models folder.

## 9. Limitations and Disclaimer

This project is developed for educational and preliminary screening purposes.
Its predictions do not certify that water is safe for drinking.

Actual water safety must be determined through appropriate certified
laboratory testing and applicable drinking-water standards.

## 10. Project Context

Developed as part of the VOIS Edunet Foundation Internship Major Project.
