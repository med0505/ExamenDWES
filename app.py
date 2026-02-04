from flask import Flask, render_template, request, redirect, session , request
import mysql.connector
import random

app = Flask(__name__)
app.secret_key = "1234"


def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="060689",   # Cambia tu contraseña MySQL
        database="flask"
    )
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(404)
def error(e):
    return render_template("404.html"),404
#Registro
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method=="POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO user (username,password) VALUES (%s,%s)", (u,p))
        uid = cur.lastrowid
        conn.commit()
        cur.close()
        conn.close()

        crear_favoritos(uid)

        session["user"] = uid
        session["role"] = "user"
        return redirect("/dashboard")
    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = get_conn()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM user WHERE username=%s AND password=%s",(u,p))
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            session["user"] = user["id"]
            session["role"] = user["role"]
            return redirect("/dashboard")
    return render_template("login.html")

# logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    uid = session["user"]
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM user WHERE id=%s", (uid,))
    user = cur.fetchone()
    cur.execute("SELECT * FROM favorite WHERE user_id=%s", (uid,))
    favs = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("dashboard.html", user=user, favs=favs)

# ---------- Admin 
@app.route("/auth")
def admin():
    if "user" not in session:
        return redirect("/login")
    if session.get("role") != "admin":
        return "No eres admin"
    return "ZONA ADMIN"

def crear_favoritos(uid):
    url = "https://api.sampleapis.com/futurama/episodes"
    data = requests.get(url).json()
    cinco = random.sample(data,5)

    conn = get_conn()
    cur = conn.cursor()
    for e in cinco:
        cur.execute(
            "INSERT INTO favorite (user_id,name,info,image) VALUES (%s,%s,%s,%s)",
            (uid, e["title"], e["desc"], e["image"])
        )
    conn.commit()
    cur.close()
    conn.close()

if __name__=="__main__":
    app.run(debug=True)


