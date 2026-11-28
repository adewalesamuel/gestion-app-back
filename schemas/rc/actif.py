from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.actif import Actif

class ActifSchema(SQLAlchemySchema):
	class Meta:
		model = Actif
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	typeActif = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(required=False)
	valeur = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateAcquisition = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	categorie = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	designation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	propriete = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nombre = auto_field(required=True)
	situationGeographique = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	capaciteSuperficie = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	piecesJustificatives = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
