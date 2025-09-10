import pandas as pd
import torch
from sklearn.model_selection import train_test_split

# بارگذاری داده‌ها
df = pd.read_csv('train.csv')

# جدا کردن ویژگی‌ها و هدف
Y = df['y']
X = df.drop('y', axis=1)

# تبدیل داده‌ها به تنسورهای PyTorch
X_t = torch.from_numpy(X.values).float()
Y_t = torch.from_numpy(Y.values).float().unsqueeze(1)

# تقسیم داده‌ها به مجموعه‌ی آموزش و تست
X_train, X_test, Y_train, Y_test = train_test_split(X_t, Y_t, test_size=0.33, random_state=42)

# افزودن ستون ۱ به ماتریس ویژگی‌ها برای ضریب آفست (bias)
def add_ones_col(X):
    ones = torch.ones((X.shape[0], 1), dtype=torch.float32)
    return torch.cat([ones, X], dim=1)

# محاسبه ضرایب رگرسیون خطی چندگانه
def multi_linear_reg(X, y):
    X = add_ones_col(X)
    Xt_X = X.T @ X
    Xt_y = X.T @ y
    w = torch.linalg.inv(Xt_X) @ Xt_y
    return w

# تابع پیش‌بینی
def prediction(X, w):
    X = add_ones_col(X)
    return X @ w

# تابع محاسبه میانگین مربع خطا (MSE)
def mse(Y_true, Y_pred):
    error = Y_pred - Y_true
    return (error.T @ error / Y_pred.shape[0]).item()

# آموزش مدل و محاسبه ضرایب
w = multi_linear_reg(X_train, Y_train)

# پیش‌بینی روی داده‌های آموزش و تست
Y_pred_train = prediction(X_train, w)
Y_pred_test = prediction(X_test, w)

# محاسبه خطا
print('MSE Train:\t', mse(Y_train, Y_pred_train))
print('MSE Test:\t', mse(Y_test, Y_pred_test))

# نمایش ضرایب نهایی مدل روی کل داده‌ها
final_w = multi_linear_reg(X_t, Y_t)
coefficients = final_w.squeeze().tolist()

# چون ستون اول ضریب آفست است
bias = coefficients[0]
coefs = coefficients[1:]

print(f"y = {coefs[0]:.4f} x_1 + {coefs[1]:.4f} x_2 + {coefs[2]:.4f} x_3 + {bias:.4f}")

# پیش‌بینی برای داده جدید
new_X = torch.tensor([90.6555, 77.4047, 33.3145])
new_X_with_bias = torch.cat([torch.tensor([1.0]), new_X])
new_Y = (new_X_with_bias * final_w.squeeze()).sum()

print(f"پیش‌بینی مقدار y برای ورودی جدید: {new_Y.item():.4f}")
