from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.demandestep import DemandeStep

class DemandeStepSchema(SQLAlchemySchema):
	class Meta:
		model = DemandeStep
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demande_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	title = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	position = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	comment = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	active = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	status = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	endDate = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	conditionValidation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	isOrderRecette = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	isOrderRecettePayment = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
