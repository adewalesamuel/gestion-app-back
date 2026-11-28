from flask import Blueprint, request, jsonify
from http import HTTPStatus

from .. import config
from ..db import session
from ..libs.jwt import JwtSessionManager
from ..libs.crypto import PasslibCrypto

# from ..utils.decorators import user_required, can
from ..core.auth.validator import LoginValidator, RegisterValidator
from ..core.um.user.repository import UserRepository
from ..core.um.user.serializer import UserSerializer
from ..core.um.user.factory import UserFactory
from ..core.auth.service import AuthService

route = Blueprint(
    'auth', 
    __name__, 
    url_prefix = config.app.get('API_PREFIX')
)

jwt_session_manager = JwtSessionManager()
passlib_crypto = PasslibCrypto()
user_factory = UserFactory()
login_validator = LoginValidator()
register_validator = RegisterValidator()
user_serializer = UserSerializer(user_factory)
user_repository = UserRepository(
    session=session,
    factory=user_factory
)
auth_service = AuthService(
    user_repository=UserRepository(
        session=session,
        factory=user_factory
    ),
    session_manager=jwt_session_manager,
    crypto=passlib_crypto,
)

@route.post(f'/register')
def register():
    validated = register_validator.validate(
        request.get_json(silent=True) or dict()
    )
    user, token = auth_service.register(validated)
    data = user_serializer.serialize(user)
    response = {
        'success': True,
        'user': data,
        'token': token
    }
    
    return jsonify(response), HTTPStatus.CREATED

@route.post(f'/login')
def login():
    validated = login_validator.validate(
        request.get_json(silent=True) or dict()
    )
    user, token = auth_service.login(validated)
    data = user_serializer.serialize(user)
    response = {
        'success': True,
        'user': data,
        'token': token
    }

    return jsonify(response), HTTPStatus.ACCEPTED