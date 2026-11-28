from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.validatorstep import ValidatorStep

class ValidatorStepSchema(SQLAlchemySchema):
	class Meta:
		model = ValidatorStep
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demandestep_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	profile = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	status = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	comment = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	validation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
