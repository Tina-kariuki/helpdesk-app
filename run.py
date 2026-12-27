import os
from dotenv import load_dotenv
from flask import Flask

load_dotenv()

from app.routes.tickets import bp as tickets_bp

def create_app() -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.register_blueprint(tickets_bp)
    return app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("FLASK_RUN_PORT") or os.environ.get("PORT") or 5050)
    app.run(host="127.0.0.1", port=port, debug=True)