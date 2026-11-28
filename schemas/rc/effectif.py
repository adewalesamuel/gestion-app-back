from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.effectif import Effectif

class EffectifSchema(SQLAlchemySchema):
	class Meta:
		model = Effectif
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	annee = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	parCategorie = auto_field(required=True)
	total = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nationalites = auto_field(required=True)
	previsionnel = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
