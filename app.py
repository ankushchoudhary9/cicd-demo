from flask import Flask
import socket
app = Flask(__name__)
@app.route("/")
def home(): return f"Hello all a final test of  Ankush's website with cicd. Great to see it working here in action live on {socket.gethostname()}"
app.run (host="0.0.0.0", port=8080)
