from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.category.factory import CategoryFactory
from ...core.gu.category.validator import CategoryValidator
from ...core.gu.category.repository import CategoryRepository
from ...core.gu.category.serializer import CategorySerializer
from ...core.gu.category.service import CategoryService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/categorys'
route = Blueprint(
	'category', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

category_validator =  CategoryValidator(session=session)
category_factory = CategoryFactory()
category_serializer = CategorySerializer(category_factory)
category_service = CategoryService(
	CategoryRepository(
		session,
		category_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-category')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		categorys, meta = category_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = category_serializer.serialize_many(categorys)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		categorys = category_service.get_all()
		data = category_serializer.serialize_many(categorys)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-category')
def store(auth: AuthEntity | None):
	validated = category_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	category = category_service.save(validated)
	data = category_serializer.serialize(category)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-category')
def show(auth: AuthEntity | None, id: int): 
	category = category_service.find_by_id(id)
	data = category_serializer.serialize(category)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-category')
def update(auth: AuthEntity | None, id: int):
	validated = category_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	category = category_service.update(
		id=id, validated=validated
	)
	data = category_serializer.serialize(category)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-category')
def delete(auth: AuthEntity | None, id: int): 
	category = category_service.delete(id)
	data = category_serializer.serialize(category)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED