from flask import Flask
from flask_cors import CORS

from .model_registry import *
from .db import Base, engine, session
from .utils.error import handle_error
from .routes.auth import route as auth_route
from .routes.user import route as user_route

def create_app():
    app = Flask(__name__, instance_relative_config=True)

    app.config['DEBUG'] = True
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    CORS(app,supports_credentials=True)

    Base.metadata.create_all(engine)

    app.register_blueprint(auth_route)
    app.register_blueprint(user_route)

    app.register_error_handler(Exception, handle_error) # type: ignore

    @app.teardown_appcontext
    def shutdown_session(exception=None) -> None:
        session.remove()

    return app

app = create_app()