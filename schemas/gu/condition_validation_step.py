from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.gu.condition_validation_step import ConditionValidationStep

class ConditionValidationStepSchema(SQLAlchemySchema):
	class Meta:
		model = ConditionValidationStep
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	step_id = auto_field(required=True)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	conditionvalidation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
