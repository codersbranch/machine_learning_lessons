# Simple Linear Regression: Salary Prediction

## Overview

This Python script demonstrates a **Simple Linear Regression** model that predicts salary based on years of experience. It includes data preparation, model training, prediction, and visualization.

## Features

* Create a sample dataset of years of experience vs salary.
* Train a linear regression model using **scikit-learn**.
* Display the model parameters (slope and intercept).
* Predict salary for a given number of years of experience.
* Visualize the actual data, best-fit line, and prediction.

## Libraries Required

* `numpy` : For numerical operations and creating arrays.
* `matplotlib` : For plotting and visualizing data.
* `scikit-learn` : For training the linear regression model.

Install the required libraries using:

```bash
pip install numpy matplotlib scikit-learn
```

## Usage

1. Clone or download the script.
2. Run the script using Python 3:

```bash
python regression.py
```

3. The script will output:

   * Slope (m) and Intercept (c) of the regression line.
   * Predicted salary for the specified years of experience.
   * A plot showing the data points, regression line, and predicted point.

## Example Output

```
Slope (m): 5.909090909090909
Intercept (c): 24.090909090909093

Predicted salary for 11 years of experience: $90,090.91
```

## Visualization

* **Blue points**: Actual salary data.
* **Red line**: Linear regression best-fit line.
* **Green cross**: Predicted salary for 11 years of experience.

## Notes

* You can modify the `X` and `y` arrays to include your own data.
* You can change `years_of_experience` to predict salary for any value.

---

Created as a simple educational example for understanding Linear Regression in Python.
