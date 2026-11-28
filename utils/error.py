import traceback
from flask import jsonify
from sqlalchemy.exc import SQLAlchemyError
from marshmallow import ValidationError
from werkzeug.exceptions import (
    HTTPException, 
    InternalServerError, 
    UnprocessableEntity,
    BadRequest
)

def handle_error(e: Exception):
    code = InternalServerError.code
    name = str(e)
    description = None
    trace = traceback.format_exception(e)
    
    if isinstance(e, ValidationError):
        code = UnprocessableEntity.code
        name = UnprocessableEntity().name
        description = e.messages

    if isinstance(e, HTTPException):
        code = e.code
        name = e.name
        description = e.description

    if isinstance(e, SQLAlchemyError):
        code = BadRequest.code
        name = e._message()
    
    return (
        jsonify(
            message=name, 
            errors=description, 
            trace=trace
        ), code)