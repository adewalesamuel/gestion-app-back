from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.hygiene import Hygiene

class HygieneSchema(SQLAlchemySchema):
	class Meta:
		model = Hygiene
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	nombreToilettes = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	systemeEauPotable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	capaciteReservoirEau = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	systemeEauxUsees = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	systemeVentilation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
