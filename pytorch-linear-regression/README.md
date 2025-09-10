
# Linear Regression with PyTorch

This project implements **Multiple Linear Regression** from scratch using **PyTorch**, without relying on high-level ML libraries like `sklearn.linear_model`. It uses a CSV dataset to train a model and predict outcomes based on three features.

## 📁 Dataset

The dataset should be a CSV file named `train.csv` with the following structure:

```

x1, x2, x3, y
float, float, float, float
...

```

Where:

- `x1`, `x2`, `x3` are the input features.
- `y` is the target variable.

## 🧠 Model

The model follows this structure:

```

y = w1 \* x1 + w2 \* x2 + w3 \* x3 + b

```

Where:
- `w1`, `w2`, `w3` are the learned weights.
- `b` is the bias term (intercept).

Weights are calculated using the **normal equation**:

```

w = (XᵀX)⁻¹Xᵀy

````

## 📦 Dependencies

- Python 3.7+
- pandas
- numpy
- torch
- scikit-learn

Install dependencies:

```bash
pip install pandas numpy torch scikit-learn
````

## 🚀 How to Run

1. Place your `train.csv` file in the same directory.
2. Run the Python script.

```bash
python your_script_name.py
```

## 🔍 Output

* **MSE (Mean Squared Error)** on training and testing sets.
* Final learned regression equation.
* Prediction for a sample input:

```python
x = [90.6555, 77.4047, 33.3145]
```

## 📈 Example Output

```
MSE Train:     123.4567
MSE Test:      135.7890
y = 2.34 x_1 + -1.23 x_2 + 0.56 x_3 + 4.78
Predicted y for new input: 187.92
```

## 📎 Notes

* Model is implemented manually using PyTorch tensors and matrix operations.
* No autograd or optimizers are used — this is pure linear algebra.
* Developed as a learning exercise for understanding the math and code behind linear regression.

