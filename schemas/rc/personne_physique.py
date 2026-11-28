from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.personne_physique import PersonnePhysique

class PersonnePhysiqueSchema(SQLAlchemySchema):
	class Meta:
		model = PersonnePhysique
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	classification_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	prenoms = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateNaissance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	lieuNaissance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nationalite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	filiation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numeroDocument = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	natureDocument = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	groupeSanguin = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	visage = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	yeux = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	taille = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	poids = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	signesParticuliers = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	contacts = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	adresse = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
