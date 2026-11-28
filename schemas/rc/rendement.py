from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.rendement import Rendement

class RendementSchema(SQLAlchemySchema):
	class Meta:
		model = Rendement
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	annee = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	tonnageManutentionne = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nombreNaviresConsignes = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
