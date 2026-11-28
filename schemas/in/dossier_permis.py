from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.dossier_permis import DossierPermis

class DossierPermisSchema(SQLAlchemySchema):
	class Meta:
		model = DossierPermis
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demande_permis_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	eleve_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
