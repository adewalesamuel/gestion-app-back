from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.payment import Payment

class PaymentSchema(SQLAlchemySchema):
	class Meta:
		model = Payment
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	referenceId = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	amount = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	sourceType = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	paymentMethod = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	comment = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	extraFields = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	status = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
