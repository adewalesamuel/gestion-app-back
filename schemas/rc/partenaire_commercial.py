from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.partenaire_commercial import PartenaireCommercial

class PartenaireCommercialSchema(SQLAlchemySchema):
	class Meta:
		model = PartenaireCommercial
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	typeActivite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nationalite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	naturePartenariat = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	adresse = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
