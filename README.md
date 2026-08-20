#Solar Power Generation Prediction

A machine learning web application that predicts solar power generation output from weather and atmospheric conditions, built with XGBoost and deployed as an interactive Streamlit app.

---

##Objective

Solar power output is highly weather-dependent and fluctuates throughout the day, which makes planning and grid management difficult for solar energy operators. The objective of this project is to build a regression model that can predict solar power generation in advance using weather parameters, enabling better load forecasting, grid balancing, and energy planning.

##Problem Statement

Solar energy output is inherently unstable — cloud cover, humidity, wind, and the sun's position all affect how much power a solar installation generates at any given time. Without a reliable forecast:

- Grid operators cannot plan power distribution efficiently.
- Excess or shortage of solar supply is only discovered after the fact.
- Manual/rule-based estimation does not capture the non-linear relationship between weather variables and power output.

Goal:Given a set of weather readings (temperature, sky cover, humidity, wind speed/direction, visibility, pressure, and solar position), predict the expected power generated (a continuous numeric value), so the problem is framed as a **supervised regression task**.

##How This Project Solves It

1. Exploratory Data Analysis(`eda1.ipynb`)
   - Inspected data types, missing values, and duplicates across the dataset.
   - Analyzed the distribution of the target variable (`power-generated`) — heavily right-skewed, with a large number of near-zero readings (nighttime/low-sun periods).
   - Examined univariate distributions and outliers for every feature via histograms and box plots.
   - Studied feature-vs-target relationships with scatter plots and a correlation heatmap to identify which weather variables most strongly influence power output.

2. Model Building & Comparison (`models.ipynb`)
   - Handled missing values via median imputation.
   - Split data into train/test sets (80/20).
   - Trained and benchmarked six regression models: Multiple Linear Regression, Ridge, Lasso, Decision Tree, XGBoost, and LightGBM.
   - Evaluated each on R², MSE, RMSE, and MAE (train and test) to compare underfitting/overfitting behavior.
   - Selected the best model by test R² score and reviewed its feature importances and residuals.
   - Saved the winning model with `joblib` as `best_model.pkl`.

3. Deployment (`app.py`)
   - Wrapped the trained model in a Streamlit web interface where a user enters live weather readings.
   - The app builds a single-row DataFrame matching the exact feature schema the model was trained on and returns an instant power generation prediction.
   - Styled with custom CSS/animations (gradient background, glassmorphism form, animated button) for a more polished, presentable UI.

##Why XGBoost Was Chosen

The linear models (Linear/Ridge/Lasso Regression) capped out around **R² ≈ 0.62** on the test set — a sign the relationship between weather and power output is non-linear and these models were underfitting. Tree-based ensemble models performed far better:

| Model | Test R² | Test RMSE | Test MAE |
|---|---|---|---|
| Linear Regression | 0.625 | 6284.50 | 4981.15 |
| Ridge Regression | 0.625 | 6286.53 | 4978.72 |
| Lasso Regression | 0.625 | 6284.51 | 4981.16 |
| Decision Tree | 0.870 | 3701.53 | 1803.72 |
| XGBoost Regressor (best) | 0.905 | 3170.75| 1620.89 |
| LightGBM Regressor | 0.892 | 3373.23 | 1624.84 |

XGBoost Regressor was selected as the final model, achieving the highest test R² (~0.90), meaning it explains about 90% of the variance in solar power generation from the given weather features — a large improvement over the ~62% explained by linear approaches.

## 📊 Dataset

- Samples:2,920 rows
- Features (9): `distance-to-solar-noon`, `temperature`, `wind-direction`, `wind-speed`, `sky-cover`, `visibility`, `humidity`, `average-wind-speed-(period)`, `average-pressure-(period)`
- Target: `power-generated`
- No missing values or duplicate rows in the cleaned dataset.

##Technical Stack

| Category | Tools |
|---|---|
| Language | Python |
| Data Handling | Pandas, NumPy |
| Visualization / EDA | Matplotlib, Seaborn |
| ML Models | Scikit-learn (Linear/Ridge/Lasso/Decision Tree), XGBoost, LightGBM |
| Model Persistence | Joblib |
| Web App / Deployment | Streamlit |
| Frontend Styling | Custom CSS (animations, glassmorphism) via `st.markdown` |

## Project Structure

```
├── app.py              # Streamlit web app (UI + inference)
├── best_model.pkl       # Trained XGBoost model (saved via joblib)
├── models.ipynb         # Model training, comparison & selection
├── eda1.ipynb           # Exploratory data analysis
├── requirements.txt      # Python dependencies
└── README.md
```
##Future Improvements

- Add time-series features (hour of day, season) to capture daily/seasonal solar cycles more explicitly.
- Hyperparameter tuning (GridSearch/Optuna) on XGBoost for further accuracy gains.
- Log-transform the target to reduce the impact of its right-skewed distribution.
- Deploy on Streamlit Community Cloud for a live public demo link.
