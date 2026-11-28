from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.coque import Coque

class CoqueSchema(SQLAlchemySchema):
	class Meta:
		model = Coque
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	materiau = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	couleur = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nomnreCoques = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	typeCoque = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateProchaineInspection = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nature = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	passageASecAnnee = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	etatGeneral = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	assechement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	ouvertureEtanche = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
