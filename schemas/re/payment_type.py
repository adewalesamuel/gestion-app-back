from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.payment_type import PaymentType

class PaymentTypeSchema(SQLAlchemySchema):
	class Meta:
		model = PaymentType
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	label = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	logoUrl = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	active = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	displayOrder = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	deleted = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
