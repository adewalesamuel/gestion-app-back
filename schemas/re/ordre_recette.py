from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.re.ordre_recette import OrdreRecette

class OrdreRecetteSchema(SQLAlchemySchema):
	class Meta:
		model = OrdreRecette
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	nomContribuable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	typeContribuable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	emailContribuable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	telephoneContribuable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	natureRecette = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantTotal = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantPaye = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	montantRestant = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	devise = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateEcheance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateCreation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateValidation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	source = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	referenceDemandeSource = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	creeParUtilisateur = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
