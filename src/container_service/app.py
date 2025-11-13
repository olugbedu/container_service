from flask import Flask

def create_app():
    app = Flask(__name__)

    # Load configuration from environment variables or config files
    app.config.from_envvar('APP_CONFIG', silent=True)

    # Register blueprints or routes
    from .router import main as main_blueprint
    app.register_blueprint(main_blueprint)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000)