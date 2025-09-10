
# Flask Subdomain Example

این پروژه یک نمونه ساده از استفاده‌ی **Subdomain Routing** در فریمورک Flask است که به شما اجازه می‌دهد بر اساس ساب‌دامین‌های مختلف، روت‌ها و صفحات متفاوتی ارائه دهید.

---

## 🔎 توضیح پروژه

- استفاده از **ساب‌دامین‌ها** برای تفکیک مسیرهای مختلف در یک اپلیکیشن Flask.
- نمایش پیام متفاوت بر اساس ساب‌دامین درخواست‌دهنده.
- نمونه مسیرهای ساده در دامنه اصلی و ساب‌دامین‌ها.

---

## ⚙️ نحوه‌ی کارکرد

- روی دامنه اصلی (`localhost:5000`) صفحه اصلی `"Hello, World!"` نمایش داده می‌شود.
- روی ساب‌دامین‌ها (`<subdomain>.localhost:5000`) پیامی مانند `"Hello, World from <subdomain>"` نمایش داده می‌شود.
- امکان تعریف روت‌های مختلف برای ساب‌دامین‌های مشخص (مثال در کد اصلی).

---

## 🚀 نحوه اجرا

1. مطمئن شوید که Python و Flask نصب شده‌اند:

```bash
pip install Flask
````

2. فایل `app.py` را اجرا کنید:

```bash
python app.py
```

3. تنظیمات مربوط به ساب‌دامین‌ها در متغیر `SERVER_NAME` قرار دارد.
   برای استفاده از ساب‌دامین در لوکال، باید تنظیمات DNS لوکال (مانند `hosts` فایل) را انجام دهید یا از ابزارهایی مثل `localhost.run` یا `ngrok` استفاده کنید.

---

## 💡 نکات مهم

* برای تست ساب‌دامین روی لوکال‌ هاست باید دامنه‌های لوکال مانند `subdomain.localhost` را به `127.0.0.1` نگاشت کنید. برای این کار می‌توانید در فایل `hosts` سیستم خود (مثلاً در ویندوز: `C:\Windows\System32\drivers\etc\hosts`) خطوط زیر را اضافه کنید:

```
127.0.0.1   localhost
127.0.0.1   subdomain.localhost
```

* مقدار `SERVER_NAME` در کانفیگ باید مطابق با دامنه یا آدرس لوکال شما باشد (مثلاً `localhost:5000`).

* Subdomain Routing زمانی کار می‌کند که درخواست به شکل `<subdomain>.<domain>` ارسال شود.

---

## 🔧 ساختار پروژه

```
flask-subdomain-example/
│
├── app.py          # فایل اصلی برنامه Flask
└── README.md       # این فایل
```

---

## 📖 کد نمونه (خلاصه)

```python
from flask import Flask

app = Flask(__name__)
app.config['SERVER_NAME'] = "localhost:5000"

@app.route('/')
def hello_world():
    return "<p>Hello, World!</p>"

@app.route('/', subdomain="<subdomain>")
def home(subdomain):
    return f'<p>Hello, World from {subdomain}</p>'

if __name__ == "__main__":
    app.run()
```


این پروژه به منظور آموزش و نمونه‌سازی نحوه‌ی استفاده از Subdomain در Flask نوشته شده است.
