from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.piece_jointe import PieceJointe

class PieceJointeSchema(SQLAlchemySchema):
	class Meta:
		model = PieceJointe
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	url = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom_fichier = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
