from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.adresse import Adresse

class AdresseSchema(SQLAlchemySchema):
	class Meta:
		model = Adresse
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	rue = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numero = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	immeuble = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	etage = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	porte = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	commune = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	quartier = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	ville = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	codePostal = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	pays = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
