from flask import Flask
from flask import request
from flask import g
from flask import session
# app = Flask(__name__)
# print(app)

def create_app():
    app=Flask(__name__)


    @app.route("/")
    def home():
        return "Hello Flask"

    @app.route("/info")
    def info():
        return request.method
    @app.route("/set-user")
    def set_user():
        g.user="admin"
        return "ok"

    app.config["SECRET_KEY"] = "my-secret"

    @app.route("/login")
    def login():
        session["user"] = "admin"
        return "Logged in"

    @app.route("/health")
    def health():
        return {
            "status": "ok"
        }
    return app


# What happens internally?
#
# Flask saves / in routing table
#
# Browser requests /
#
# Flask calls home()
#
# Return value → HTTP response

