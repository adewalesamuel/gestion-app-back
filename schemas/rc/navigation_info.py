from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.navigation_info import NavigationInfo

class NavigationInfoSchema(SQLAlchemySchema):
	class Meta:
		model = NavigationInfo
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	zoneNavigation = auto_field(required=True)
	distanceCote = auto_field(required=True)
	nombrePassagersMax = auto_field(required=True)
	navigationNuit = auto_field(required=True)
	navigationMauvaisTemps = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
