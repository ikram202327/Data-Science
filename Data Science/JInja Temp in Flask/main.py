from flask import Flask, render_template, request

app = Flask(__name__)
@app.route("/")
def hello_world():
    name = "Rehan"
    age =  20
    luckno = [1,8,54,39,48]
    footer = "<p> This is Footer passed from main.py</p>"
    return render_template("index.html", name = name, a = age,
                            lucky = luckno, foot = footer)

app.run(debug = True)