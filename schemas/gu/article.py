from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.article import Article

class ArticleSchema(SQLAlchemySchema):
	class Meta:
		model = Article
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	category_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	user_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	article_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	image = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	title = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	slug = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	published = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	username = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	createdby = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	updatedby = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
