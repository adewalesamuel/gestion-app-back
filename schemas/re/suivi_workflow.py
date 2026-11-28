from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.suivi_workflow import SuiviWorkflow

class SuiviWorkflowSchema(SQLAlchemySchema):
	class Meta:
		model = SuiviWorkflow
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	etape_actuelle = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	responsable_actuelle = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_etape = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
