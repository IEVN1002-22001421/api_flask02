from flask import flask





app = flask(__name__)
@app.route('/')
def home():
    return "Hello,World"

@app.route('/hola')
def about():
    return"Hola"
@app.route('/user/<string:user>')
def user (user):
    return f"Hello. {user}"
@app.route("/numero/<int:num>")
def func(num):
    return f"El numero es:{num}"
@app.route("/suma/<int:num1>/<int:num2>")
def suma(num1,num2):
    return f"La suma es: {num1 + num2}"

@app.route("user/<int:id>/string:username>")
def username(id,username):
    return "ID: {} nombre: {}".format(id,username)
@app.route("/suma/<float:num1>/<float:num2>")

def suma2(num1,num2):
    return f"La suma es: {num1 + num2}"

@app.route ("/default/")
@app.route ('/default/<string:dft')
def func2(dft="sss"):
    return f"elvalorde dft es" + dft
if __name__ =='_main_':
    app.run(debug=True)