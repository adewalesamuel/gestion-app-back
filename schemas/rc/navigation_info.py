from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.navigation_info import NavigationInfo

class NavigationInfoSchema(SQLAlchemySchema):
	class Meta:
		model = NavigationInfo
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	zoneNavigation = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	distanceCote = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nombrePassagersMax = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	navigationNuit = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	navigationMauvaisTemps = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
