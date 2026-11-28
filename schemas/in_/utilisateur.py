from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.in_.utilisateur import Utilisateur

class UtilisateurSchema(SQLAlchemySchema):
	class Meta:
		model = Utilisateur
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	identifiant = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom_complet = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	role = auto_field(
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
	mot_de_passe = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
