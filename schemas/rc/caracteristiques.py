from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.caracteristiques import Caracteristiques

class CaracteristiquesSchema(SQLAlchemySchema):
	class Meta:
		model = Caracteristiques
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	longueurHorstTout = auto_field(required=True)
	largeurHorsTout = auto_field(required=True)
	tirantEau = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	tonnageBrut = auto_field(required=True)
	tonnageNet = auto_field(required=True)
	puissanceMoteur = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
