import logging, secrets
from flask import Flask, abort, request, session
import config
from core import database
from routes.web import bp

def create_app(db_path=config.DATABASE):
    app = Flask(__name__)
    app.config.from_object(config)
    app.config["DATABASE"] = db_path
    database.init(db_path)

    @app.before_request
    def guard():
        if request.host.split(":")[0] not in ("127.0.0.1", "localhost"):
            abort(403)
        session.setdefault("csrf", secrets.token_hex(16))
        if request.method == "POST" and request.form.get("csrf") != session["csrf"]:
            abort(400)

    app.register_blueprint(bp)
    return app

if __name__ == "__main__":
    logging.basicConfig(filename="instance/app.log", level=logging.INFO)
    create_app().run(host="127.0.0.1", port=5000)
