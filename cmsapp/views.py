from cmsapp import app, db
from flask import render_template, request, session, jsonify
import cmsapp.models
from cmsapp.models import Category
import requests 
app.config['CORS_HEADERS'] = 'application/json'

@app.errorhandler(404)
def Er404(error):
    return render_template("error_404.html"), 404
@app.route("/")
def Homepage():
    cats = Category.query.all()
    return render_template("writer_form.html",cats=cats)

@app.route("/auth")
def UserAuth():
    return render_template("auth.html")
@app.route("/signup-control", methods=["POST"])
def sgnupControl():
    user_name=request.form["name"]
    user_email=request.form["email"]
    user_pass=request.form["pass"]
    try:
        user = cmsapp.models.User (name=user_name,email=user_email,password=user_pass)
        db.session.add(user)
        db.session.commit()
        return "User created"
    except Exception as e:
        return "error" + str(e)
@app.route("/login-control", methods=["POST"])
def loginCtrl():
    user_email=request.form["your_email"]
    user_pass=request.form["your_pass"]
    #is_email_ok = cmsapp.models.User.query.filter(cmsapp.models.User.email==user_email).scalar() is not None
    #is_pass_ok = cmsapp.models.User.query.filter(cmsapp.models.User.password == user_pass).scalar() is not None
     # and cmsapp.models.User.password == user_pass)
    user = cmsapp.models.User.query.filter_by(email = user_email).first()
    is_everything_ok = user.password == user_pass
    if is_everything_ok:
        return "Logged in"
    else:
        return "Login failed"

@app.route("/categories")
def cats():
    #categories = cmsapp.models.Category.query().all()
    try:
        categories = Category.query.all()
    except Exception as e:
        pass
    return render_template("add_category.html", cats = categories)
@app.route("/addcat", methods=["POST"])
def addcat():
    try:
        category_name=cmsapp.models.Category(name=request.form["cat_name"])
        db.session.add(category_name)
        db.session.commit()
        return "دسته بندی با موفقیت اضافه شد"
    except Exception as e:
        return "مشکلی رخ داده دوباره تلاش کنید"

@app.route("/addarticle", methods=["POST"])
def AddArticle():
    cat_id =request.form["article_category"]
    article_title =request.form["article_title"]
    article_writer =request.form["article_author"]
    article_text =request.form["article"]
    try:
        goal_cat=Category.query.get(cat_id)
        goal_article=cmsapp.models.Article(writer=article_writer,title=article_title,text=article_text)
        goal_cat.articles.append(goal_article)
        db.session.add(goal_cat)
        db.session.commit()
        return "موفق"
    except Exception as e:
        return "ناموفق" + "<br>" + str(e)
def api_call():
    #url = 'https://rest.coinapi.io/v1/ohlcv/BINANCE_SPOT_BTC_USDT/history?period_id=1HRS&time_start=2022-01-10T00:00:00&time_end=2021-12-24T23:59:00'
    url = 'https://rest.coinapi.io/v1/ohlcv/BINANCE_SPOT_BTC_USDT/history?period_id=1HRS&time_start=2022-01-11T16:00:00'
    headers = {'X-CoinAPI-Key' : 'XXXXXX'}
    response = requests.get(url, headers=headers)
    data = response.json()
    return data
@app.route("/priceapi", methods=["GET"])
def api():
    dic1=api_call()
    data = jsonify(dic1)
    data.headers.add("Access-Control-Allow-Origin", "*")
    return  data
@app.route("/apii", methods=["GET"])
def apii():
    dic1=[{
    "high": 2,
    "open": 1.2,
    "close": 1.5,
    "low": 1},
    {"high": 3,
    "open": 1.3,
    "close": 1.6,
    "low": 1.2}
    ]
    dic2=jsonify(dic1)
    dic2.headers.add("Access-Control-Allow-Origin", "*")
    return  dic2
#@app.rout("/svelte")
#def svl():
    #return send_from_directory('C:\Users\saleh\Downloads\notus-svelte-main\notus-svelte-main\public','index.html')