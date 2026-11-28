from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.inscription_examen import InscriptionExamen

class InscriptionExamenSchema(SQLAlchemySchema):
	class Meta:
		model = InscriptionExamen
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	examen_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dossier_permis_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	resultat = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
