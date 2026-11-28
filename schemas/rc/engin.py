from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.engin import Engin

class EnginSchema(SQLAlchemySchema):
	class Meta:
		model = Engin
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	classification_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	proprietaire_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	operateur_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	immatriculation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateImmatriculation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	pavillon = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	portEnregistrement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	anneeConstruction = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	lieuConstruction = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	materiauxConstruction = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	membreEquipage = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	caracteristiques = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	coque = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	propulsion = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	documentsBord = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	equipementsProtectionIncendie = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	navigation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	hygiene = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
