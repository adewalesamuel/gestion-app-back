from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.demande_visite import DemandeVisite

class DemandeVisiteSchema(SQLAlchemySchema):
	class Meta:
		model = DemandeVisite
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	client_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	navire_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_demande = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	motif = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
