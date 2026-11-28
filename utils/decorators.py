from functools import wraps
from flask import request
from werkzeug.exceptions import Unauthorized, Forbidden

from ..utils import string
from ..libs.jwt import JwtSessionManager

def user_required(f):
    @wraps(f)
    def decorator(*args, **kwargs):
        session_manager = JwtSessionManager()
        token = string.get_bearer_token(
            request.headers.get('authorization', '')
        )

        if session_manager.is_token_valid(token) is False:
            raise Unauthorized('unauthorized')

        auth = session_manager.decode_token(token)
        if auth is None: raise Unauthorized('unauthorized')
        return f(auth, *args, **kwargs)
    return decorator


# def admin_required(f):
#     @wraps(f)
#     def decorator(*args, **kwargs):
#         session_manager = JwtSessionManager('admin')
#         token = string.get_bearer_token(
#             request.headers.get('authorization', '')
#         )

#         if session_manager.is_token_valid(token):
#             raise Unauthorized('unauthorized')

#         auth = session_manager.decode_token(token)
#         if auth is None: raise Unauthorized('unauthorized')
#         return f(auth, *args, **kwargs)
#     return decorator


# def can(permission):
#     def decorator(f):
#         @wraps(f)
#         def wrapper(*args, **kwargs):
#             current_user: AuthEntity = args[0]
            
#             if (
#                 current_user.role is None or
#                 permission not in current_user.role.permissions
#                 ):
#                 raise Forbidden('access denied')

#             return f(*args, **kwargs)
#         return wrapper
#     return decorator