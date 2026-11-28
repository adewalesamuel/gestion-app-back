from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.gu.workflow_type import WorkflowType

class WorkflowTypeSchema(SQLAlchemySchema):
	class Meta:
		model = WorkflowType
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
