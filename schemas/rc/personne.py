from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.personne import Personne

class PersonneSchema(SQLAlchemySchema):
	class Meta:
		model = Personne
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	classification_id = auto_field(required=True)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	prenoms = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateNaissance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	lieuNaissance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nationalite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	filiation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	contacts = auto_field(required=True)
	adresse = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
