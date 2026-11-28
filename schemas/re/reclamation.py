from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.reclamation import Reclamation

class ReclamationSchema(SQLAlchemySchema):
	class Meta:
		model = Reclamation
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numeroReclamation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numeroOrdre = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	typeReclamation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	criticite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	objet = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateCreation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
