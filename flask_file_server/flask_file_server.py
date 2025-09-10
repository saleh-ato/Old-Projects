from flask import Flask, send_file

app=Flask(__name__)
@app.route("/")
def filer():
    return send_file("1.zip")
app.run(host="0.0.0.0")