from flask import Flask, render_template, request, redirect, url_for, session
#from flask_migrate import Migrate
# import os
from flask_socketio import SocketIO, join_room, leave_room, emit
from flask_session import Session 
app=Flask(__name__)
app.debug=1
app.config['SECRET_KEY'] = 'lssr9j4tc9eyliz66nxur8bs496adpnol9rv4naai4'
app.config['SESSION_TYPE'] = 'filesystem'

Session(app)

socketio= SocketIO(app, manage_session=False)

@app.route("/", methods=['GET','POST'])
def index():
    return render_template('index.html')

@app.route("/chat", methods=['GET','POST'])
def chat():
    if(request.method=='POST'):
        username= request.form.get('username')
        room= request.form.get('room')
        session['username'] = username
        session['room'] = room
        return render_template('chat.html', session=session)
    else:
        if (session.get('username') is not None):
            return render_template('chat.html', session=session)
        else:
            return redirect(url_for('index'))

@socketio.on('join', namespace='/chat')
def join(message):
    room = session.get('room')
    join_room(room)
    emit('status',{'msg':session.get('username') + ' has entered the room'}, room=room)

@socketio.on('text', namespace='/chat')
def text(message):
    room = session.get('room')
    emit('message',{'msg': session.get('username') + ':' + message['msg']}, room=room)

@socketio.on('left', namespace='/chat')
def left(message):
    room = session.get('room')
    username = session.get('username')
    leave_room(room)
    session.clear()
    emit('status',{'msg':session.get('username') + ' has left the room'}, room=room)


if __name__=="__main__":
    # app.run()
    socketio.run(app)