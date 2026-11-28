from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.personne_morale import PersonneMorale

class PersonneMoraleSchema(SQLAlchemySchema):
	class Meta:
		model = PersonneMorale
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
	nomSociete = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	formeJuridique = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateCreation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	siegeSocial = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	canalVHF = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	portsActvites = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	capitalSocial = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	partIvoirienne = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	compteContribuable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	actifs = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	compteBancaires = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	partenaires = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	investissementPrevisionnels = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	representants = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
