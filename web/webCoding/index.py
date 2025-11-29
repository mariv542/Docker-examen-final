from flask import Flask
import mysql.connector
import os

app = Flask(__name__)
@app.route('/')

def home():
    try:
        conn = mysql.connector.connect(
            host = os.getenv("DB_HOST"),
            user = os.getenv("DB_USER"),
            password = os.getenv("DB_PASS"),
            database = os.getenv("DB_NAME"))
        conn.close()
    except Exception as e:
        mensaje = f"<h2>Error{str(e)}</h2>"
        with open ("views/index.html", "r") as f: html = f.read()
        return mensaje + "<hr>" + html 
    if __name__ == '__main__':
        app.run(host = "0.0.0.0", port = 5000)
            