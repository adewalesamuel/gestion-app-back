from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.payment_type_field import PaymentTypeField

class PaymentTypeFieldSchema(SQLAlchemySchema):
	class Meta:
		model = PaymentTypeField
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	payment_type_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	fieldName = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	fieldLabel = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	fieldType = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	required = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	displayOrder = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	placeholder = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	logoUrl = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	deleted = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
