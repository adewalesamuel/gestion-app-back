from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.investissement import Investissement

class InvestissementSchema(SQLAlchemySchema):
	class Meta:
		model = Investissement
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	typeInvestissement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantPrevu = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	datePrevisionnelle = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	annee = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantPrevisionnel = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
