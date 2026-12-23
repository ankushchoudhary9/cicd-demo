from flask import Flask
import socket
app = Flask(__name__)
@app.route("/")
def home(): return f"Hello from Ankush's with a cicd website {socket.gethostname()}"
app.run (host="0.0.0.0", port=8080)
