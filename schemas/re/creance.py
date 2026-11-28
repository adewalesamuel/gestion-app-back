from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.creance import Creance

class CreanceSchema(SQLAlchemySchema):
	class Meta:
		model = Creance
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numeroOrdre = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	typeCreance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantInitial = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantPaye = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantRestant = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	devise = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateEcheance = auto_field(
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
	joursDeRetard = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	tauxPaiement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
