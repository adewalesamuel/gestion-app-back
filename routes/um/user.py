from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.user.factory import UserFactory
from ...core.um.user.validator import UserValidator
from ...core.um.user.repository import UserRepository
from ...core.um.user.serializer import UserSerializer
from ...core.um.user.service import UserService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/users'
route = Blueprint(
	'user', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

user_validator =  UserValidator(session=session)
user_factory = UserFactory()
user_serializer = UserSerializer(user_factory)
user_service = UserService(
	UserRepository(
		session,
		user_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-user')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		users, meta = user_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = user_serializer.serialize_many(users)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		users = user_service.get_all()
		data = user_serializer.serialize_many(users)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-user')
def store(auth: AuthEntity | None):
	validated = user_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	user = user_service.save(validated)
	data = user_serializer.serialize(user)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-user')
def show(auth: AuthEntity | None, id: int): 
	user = user_service.find_by_id(id)
	data = user_serializer.serialize(user)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-user')
def update(auth: AuthEntity | None, id: int):
	validated = user_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	user = user_service.update(
		id=id, validated=validated
	)
	data = user_serializer.serialize(user)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-user')
def delete(auth: AuthEntity | None, id: int): 
	user = user_service.delete(id)
	data = user_serializer.serialize(user)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED