from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.demande import Demande

class DemandeSchema(SQLAlchemySchema):
	class Meta:
		model = Demande
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demarche_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	demande_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	step_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	user_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	codeDemande = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	title = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	price = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	status = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	active = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	position = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	payment_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
