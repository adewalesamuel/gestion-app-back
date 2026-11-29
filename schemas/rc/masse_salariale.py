from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.masse_salariale import MasseSalariale

class MasseSalarialeSchema(SQLAlchemySchema):
	class Meta:
		model = MasseSalariale
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	annee = auto_field(required=True)
	administratif = auto_field(required=True)
	technique = auto_field(required=True)
	autres = auto_field(required=True)
	total = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
