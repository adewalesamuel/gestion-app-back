from marshmallow import (
    validates_schema, 
    Schema,
    fields,
    validate, 
    ValidationError,
    EXCLUDE
)

class RegisterSchema(Schema):        
    class Meta:
        unknown = EXCLUDE

    first_name = fields.Str(
        validate=validate.Length(max=225)
    )
    last_name = fields.Str(
        validate=validate.Length(max=225)
    )
    email = fields.Email(
        validate=[
            validate.Email(), 
            validate.Length(max=225)
        ], 
        required=True
    )
    password = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True
    )

class LoginSchema(Schema):        
    class Meta:
        unknown = EXCLUDE

    email = fields.Email(
        validate=[
            validate.Email(), 
            validate.Length(max=225)
        ], 
        required=True
    )
    password = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True
    )

class ForgotPasswordSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    password = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True
    )
    password_confirmation = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True
    )
    token = fields.Str(
        validate=validate.Length(min=6, max=225), 
        required=True
    )
    
    @validates_schema
    def validate_password(self, data, **kwargs):
        if data.get('password') != data.get('password_confirmation'):
            raise ValidationError('password must be equal to password_confirmation')

class ResetPasswordSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    password = fields.Str(
        validate=validate.Length(min=6, max=225)
    )
    password_confirm = fields.Str(
        validate=validate.Length(min=6, max=225)
    )
    
    @validates_schema
    def validate_password(self, data, **kwargs):
        if data['password'] != data['password_confirm']:
            raise ValidationError('password must be equal to password_confirm')