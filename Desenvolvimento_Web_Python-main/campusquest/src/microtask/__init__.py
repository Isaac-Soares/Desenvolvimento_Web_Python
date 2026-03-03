from flask import render_template
from flask import Flask
def create_app():
    from .blueprints.pages import bp as pages_bp
    from .blueprints.missions import bp as missions_bp
    from .blueprints.notices import bp as notices_bp
    from .blueprints.greet import bp as greet_bp
    app = Flask(__name__)
    app.register_blueprint(pages_bp)
    app.register_blueprint(missions_bp)
    app.register_blueprint(notices_bp)
    app.register_blueprint(greet_bp)

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("errors/404.html")
    return app

