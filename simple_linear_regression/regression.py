# simple_linear_regression_salary.py

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# ===========================
# Step 1: Create Sample Dataset
# ===========================
# Experience in years (X) vs Salary in $1000 (y)
X = np.array([ 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
y = np.array([35, 40, 45, 50, 55, 60, 70, 75, 85])

# ===========================
# Step 2: Train the Model
# ===========================
model = LinearRegression()
model.fit(X, y)

# ===========================
# Step 3: Print Model Parameters
# ===========================
print("Slope (m):", model.coef_[0])
print("Intercept (c):", model.intercept_)

# ===========================
# Step 4: Predict Salary for New Experience
# ===========================
years_of_experience = 11
predicted_salary = model.predict(np.array([[years_of_experience]]))
print(f"\nPredicted salary for {years_of_experience} years of experience: ${predicted_salary[0]*1000:.2f}")

# ===========================
# Step 5: Visualize the Data
# ===========================
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, model.predict(X), color='red', label='Best Fit Line')
plt.scatter([[years_of_experience]], predicted_salary, color='green', label=f'Prediction ({years_of_experience} yrs)', marker='x', s=100)
plt.xlabel('Years of Experience')
plt.ylabel('Salary ($1000)')
plt.title('Simple Linear Regression: Salary vs Experience')
plt.legend()
plt.show()
