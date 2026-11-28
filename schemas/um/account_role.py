from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.account_role import AccountRole

class AccountRoleSchema(SQLAlchemySchema):
	class Meta:
		model = AccountRole
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	user_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	role = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
