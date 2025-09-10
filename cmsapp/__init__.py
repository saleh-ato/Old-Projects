from flask import Flask, render_template, request, make_response, session, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app=Flask(__name__)
app.config['SECRET_KEY'] = 'lssr9j4tc9eyliz66nxur8l9rv4ntai4'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#filedir=os.path.dirname(__file__)
filedir=os.path.dirname(os.path.abspath(__file__))
goalroute=os.path.join(filedir,"app.db")
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///"+goalroute
db= SQLAlchemy(app)

import cmsapp.models 
import cmsapp.views 
