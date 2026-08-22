import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
import numpy as np

housing = fetch_california_housing(as_frame=True)

df = housing.frame

# print(f"Callifornia Housing Data:")
# print(df.head())

X = df.drop("MedHouseVal", axis=1)
y = df['MedHouseVal']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error : {mse}")
print(f"R2 Score : {r2}")

print("Model Coefficients:")
print(f"Intercept : {model.intercept_}")
print(f"Coefficients : {model.coef_}")

coef_df = pd.DataFrame(model.coef_, X.columns, columns=['Coefficient'])

print(f"Coefficients for each feature")
print(coef_df)

# Test Model with new data
new_data = pd.DataFrame({
    'MedInc' : [5],
    'HouseAge' : [30],
    'AveRooms' : [6],
    'AveBedrms' : [1],
    'Population' : [500],
    'AveOccup' : [3],
    'Latitude' : [34.05],
    'Longitude' : [-118.25]
})

predicted_price = model.predict(new_data)
# print(predicted_price)
print(f"Predicted House Price : ${predicted_price[0]:,.2f}")