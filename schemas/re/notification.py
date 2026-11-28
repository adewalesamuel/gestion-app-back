from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.notification import Notification

class NotificationSchema(SQLAlchemySchema):
	class Meta:
		model = Notification
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	ordre_recette_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type_notification = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	message = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	destinataire = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_envoi = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut_envoi = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
