from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.equipement_protection import EquipementProtection

class EquipementProtectionSchema(SQLAlchemySchema):
	class Meta:
		model = EquipementProtection
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	typeEquipement = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	marque = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	modele = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateFabrication = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateDerniereVerification = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateProchaineVerification = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
