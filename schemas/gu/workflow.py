from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.workflow import Workflow

class WorkflowSchema(SQLAlchemySchema):
	class Meta:
		model = Workflow
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	workflow_type_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	applicationowner = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	version = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	isactive = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
