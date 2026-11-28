from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.in_.client import Client

class ClientSchema(SQLAlchemySchema):
	class Meta:
		model = Client
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	email = auto_field(
		validate=[
			validate.Email(),
			validate.Length(max=225)
		],
		required=True
	)
	telephone = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numero_agrement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	adresse = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
