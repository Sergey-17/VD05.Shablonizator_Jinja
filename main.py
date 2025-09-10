from flask import Flask, render_template
from dotenv import load_dotenv
import os


load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template("index.html", title="Главная")

    @app.route("/recipes")
    def recipes():
        return render_template("recipes.html", title="Рецепты")

    @app.route("/about")
    def about():
        return render_template("about.html", title="О нас")

    return app


if __name__ == "__main__":
    app = create_app()
    host = os.getenv("FLASK_HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    app.run(host=host, port=port, debug=debug)


