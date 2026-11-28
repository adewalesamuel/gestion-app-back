from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.step import Step

class StepSchema(SQLAlchemySchema):
	class Meta:
		model = Step
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	position = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	step_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	workflow_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
