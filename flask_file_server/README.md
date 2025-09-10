
# Flask File Server

A minimal Flask application to serve a file (e.g., a ZIP archive) over HTTP.

## 🚀 Features

- Serves a specific file (`1.zip`) when the root URL `/` is accessed.
- Lightweight and easy to deploy.
- Useful for quick file sharing over a local or remote network.

## 🧾 Requirements

- Python 3.x
- Flask

Install Flask with:

```bash
pip install flask
````

## 🛠️ Usage

Place the file you want to serve in the same directory as the script and name it `1.zip`.

Run the server:

```bash
python flask_file_server.py
```

By default, it runs on `http://0.0.0.0:5000/`, so it will be accessible from any device in your network.

## 🔐 Security Note

This is a minimal example and does **not** include authentication or security features. Do **not** use it as-is in production environments.

## 📁 Customization

To change the file being served, modify this line:

```python
return send_file("1.zip")
```

Replace `"1.zip"` with any file path you want to serve.
