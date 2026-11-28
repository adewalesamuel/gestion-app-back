from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.reglement import Reglement

class ReglementSchema(SQLAlchemySchema):
	class Meta:
		model = Reglement
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montant = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	devise = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	modeReglement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	lieuPaiement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	reference = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	datePaiement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateEnregistrement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
