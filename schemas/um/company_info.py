from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.company_info import CompanyInfo

class CompanyInfoSchema(SQLAlchemySchema):
	class Meta:
		model = CompanyInfo
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	account_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	email = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	city = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	town = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	street = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	building = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	floor = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	door = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	district = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
