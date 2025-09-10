from flask import Flask, render_template, request, make_response, session, url_for, flash, redirect, send_from_directory
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os
import bcrypt
import time

UPLOAD_FOLDER= './uploads'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'webp'}

app=Flask(__name__)
app.config['SECRET_KEY'] = 'lssr9j4tc9eyliz69nx5r8l9rv4naai4'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER']=UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1000 * 1000
filedir=os.path.dirname(os.path.abspath(__file__))
goalroute=os.path.join(filedir,"app.db")
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///"+goalroute
db= SQLAlchemy(app)
migrate = Migrate(app, db)
upload_folder=os.path.join(filedir,UPLOAD_FOLDER)

from .auth import auth as auth_blueprint
app.register_blueprint(auth_blueprint)
# blueprint for non-auth parts of app
from .main import main as main_blueprint
app.register_blueprint(main_blueprint)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upp')
def upp():
    return str(allowed_file('hello.jpg'))

@app.route('/uploader', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # check if the post request has the file part
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['file']
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):

            if os.path.exists(os.path.join(upload_folder,file.filename)):
                filename = secure_filename(time.asctime()[4:20] + file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'],  filename))
                return redirect(url_for('download_file', name=filename))
            else:
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                return redirect(url_for('download_file', name=filename))
    return '''
    <!doctype html>
    <title>Upload new File</title>
    <h1>Upload new File</h1>
    <form method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    '''

@app.route('/uploads/<name>')
def download_file(name):
    return send_from_directory(app.config["UPLOAD_FOLDER"], name)

@app.route("/")
def mainHandler():
    return "hello"

@app.route("/hasher")
def hashHandler():
    ps='a'
    a=ps.encode('utf-8')
    psw = passwordHandler(a)
    return psw.passHashreturns()
    return repr(psw)
@app.route("/hasher/<st>")
def hashingEquality(st):
    ps='a'
    psHashed=bcrypt.hashpw(ps.encode('utf-8'),bcrypt.gensalt())
    return str(bcrypt.hashpw(st.encode('utf-8'),psHashed)) + '<br/>' + str(psHashed)

@app.route("/usermaker/<userpass>")
def userMaker(userpass):
    '''userpass=a'''
    userPasw=bcrypt.hashpw(userpass.encode('utf-8'),bcrypt.gensalt())
    newUser=User(eMail='a@a.a',fName='fake',lName='faker',address1='fake city',passWord=userPasw)
    db.session.add(newUser)
    db.session.commit()
    return 'ok'

@app.route("/passauth/<email>/<userpass>")
def userAuth(email,userpass):
    '''give the same userpass'''
    userGet = User.query.filter_by(eMail=email).first()
    if bcrypt.hashpw(userpass.encode('utf-8'),userGet.passWord)==userGet.passWord:
        return 'Authenticated'
    else:
        return 'Authentication failed'
#---------------------- models --------------------

class passwordHandler():
    def __init__(self,passWord):
        self.hashPassword = bcrypt.hashpw(passWord, bcrypt.gensalt())
    def passHashreturns(self):
        return str(self.hashPassword)
    def __repr__(self):
        hpw= self.hashPassword
        return str(hpw)
    def isEqual(self,notHashedpassword,hashedPassword):
        if hashedPassword == bcrypt.hashpw(notHashedpassword, hashedPassword):
            return 'a'#str(hashedPassword)
        else:
            return 'True'


class User(db.Model):
    userid=db.Column(db.Integer, primary_key=True, autoincrement=True)
    eMail=db.Column(db.String(60))
    fName=db.Column(db.String(30))
    lName=db.Column(db.String(50))
    address1=db.Column(db.Text)
    address2=db.Column(db.Text)
    zipCode=db.Column(db.String(20))
    usCity=db.Column(db.String(30))
    usState=db.Column(db.String(30))
    country=db.Column(db.String(30))
    phoneNum=db.Column(db.String(30))
    passWord=db.Column(db.String(20), nullable=False)
    def verifyPassword(self, passWord):
        pwhash = bcrypt.hashpw(passWord, self.passWord)
        return self.password == pwhash

class Product(db.Model):
    prId=db.Column(db.Integer, primary_key=True, autoincrement=True)
    prPrice=db.Column(db.Float, nullable=False)
    prName=db.Column(db.String(100), nullable=False)
    prDescription=db.Column(db.Text, nullable=False)
    prImage=db.Column(db.Text, nullable=False)
    prStock=db.Column(db.Integer)
    #category_id = db.Column(db.Integer , db.Foreignkey("category.id") , nullable=False)
    category_id = db.Column(db.Integer , db.ForeignKey("category.id") , nullable=False)
    category= db.relationship("Category", backref=db.backref("articles"))
    prWriter=db.Column(db.String(50), nullable=False)

class Category(db.Model):
    id=db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50))

#class shoppingBag(db.Model):
    '''
    user_id= db.Column(db.Integer, db.ForeignKey("user.userid"), nullable=False)
    productid= db.Column(db.Integer, db.ForeignKey("product.prId"), nullable=False)
    '''
shoppingBag = db.Table('shoppingbag',
    db.Column('user_id', db.Integer, db.ForeignKey('user.userid'), primary_key=True),
    db.Column('productid', db.Integer, db.ForeignKey('product.prId'), primary_key=True)
)


'''class inrates(db.Model):
    #Interest Rates
    id=db.Column(db.Integer, primary_key=True, autoincrement=True)
    InRate=db.Column(db.Float)
    Country=db.Column(db.String(50), nullable=False)
class BTC_prc(db.Model):
    #btc prices table
    id=db.Column(db.Integer, primary_key=True, autoincrement=True)
    time_Open=db.Column(db.String(30))
    Open=db.Column(db.Float)
    Close=db.Column(db.Float)
    High=db.Column(db.Float)
    Low=db.Column(db.Float)
    Volume=db.Column(db.Float)
    trades_Count=db.Column(db.Integer)
'''

if __name__=='__main__':
    app.run(port=80,debug=True)
