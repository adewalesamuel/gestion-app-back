from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.config_assignation import ConfigAssignation

class ConfigAssignationSchema(SQLAlchemySchema):
	class Meta:
		model = ConfigAssignation
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	step_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	profile_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	required = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
