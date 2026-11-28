from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.article.factory import ArticleFactory
from ...core.gu.article.validator import ArticleValidator
from ...core.gu.article.repository import ArticleRepository
from ...core.gu.article.serializer import ArticleSerializer
from ...core.gu.article.service import ArticleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/articles'
route = Blueprint(
	'article', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

article_validator =  ArticleValidator(session=session)
article_factory = ArticleFactory()
article_serializer = ArticleSerializer(article_factory)
article_service = ArticleService(
	ArticleRepository(
		session,
		article_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-article')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		articles, meta = article_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = article_serializer.serialize_many(articles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		articles = article_service.get_all()
		data = article_serializer.serialize_many(articles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.get(f'/user{ENDPOINT}')
@user_required
# @can('index-article')
def index_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		articles, meta = article_service.get_paginated_by_user_id(
			user_id=auth.id, page=page, page_size=MAX_PAGE_SIZE
		)
		data = article_serializer.serialize_many(articles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		articles = article_service.get_all_by_user_id(auth.id)
		data = article_serializer.serialize_many(articles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-article')
def store(auth: AuthEntity | None):
	validated = article_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	article = article_service.save(validated)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED
	
	
@route.post(f'/user{ENDPOINT}')
@user_required
# @can('store-article')
def store_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	validated = article_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	article = article_service.save_by_user_id(
		validated, user_id=auth.id
	)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-article')
def show(auth: AuthEntity | None, id: int): 
	article = article_service.find_by_id(id)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK
	
	
@route.get(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('show-article')
def show_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized

	article = article_service.find_by_user_id(
		id=id, user_id=auth.id
	)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-article')
def update(auth: AuthEntity | None, id: int):
	validated = article_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	article = article_service.update(
		id=id, validated=validated
	)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.put(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('update-article')
def update_by_user(auth: AuthEntity, id: int):
	if auth.id is None: raise Unauthorized

	validated = article_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	article = article_service.update_by_user_id(
		id=id, validated=validated, user_id=auth.id
	)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-article')
def delete(auth: AuthEntity | None, id: int): 
	article = article_service.delete(id)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.delete(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('delete-article')
def delete_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized 

	article = article_service.delete_by_user_id(
		id=id, user_id=auth.id
	)
	data = article_serializer.serialize(article)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED