from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.compte_bancaire import CompteBancaire

class CompteBancaireSchema(SQLAlchemySchema):
	class Meta:
		model = CompteBancaire
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	numeroCompte = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nomBanque = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	codeBanque = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	rib = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
