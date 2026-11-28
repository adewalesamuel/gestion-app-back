from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.authority.factory import AuthorityFactory
from ...core.um.authority.validator import AuthorityValidator
from ...core.um.authority.repository import AuthorityRepository
from ...core.um.authority.serializer import AuthoritySerializer
from ...core.um.authority.service import AuthorityService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/authoritys'
route = Blueprint(
	'authority', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

authority_validator =  AuthorityValidator(session=session)
authority_factory = AuthorityFactory()
authority_serializer = AuthoritySerializer(authority_factory)
authority_service = AuthorityService(
	AuthorityRepository(
		session,
		authority_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-authority')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		authoritys, meta = authority_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = authority_serializer.serialize_many(authoritys)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		authoritys = authority_service.get_all()
		data = authority_serializer.serialize_many(authoritys)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.get(f'/user{ENDPOINT}')
@user_required
# @can('index-authority')
def index_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		authoritys, meta = authority_service.get_paginated_by_user_id(
			user_id=auth.id, page=page, page_size=MAX_PAGE_SIZE
		)
		data = authority_serializer.serialize_many(authoritys)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		authoritys = authority_service.get_all_by_user_id(auth.id)
		data = authority_serializer.serialize_many(authoritys)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-authority')
def store(auth: AuthEntity | None):
	validated = authority_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	authority = authority_service.save(validated)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED
	
	
@route.post(f'/user{ENDPOINT}')
@user_required
# @can('store-authority')
def store_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	validated = authority_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	authority = authority_service.save_by_user_id(
		validated, user_id=auth.id
	)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-authority')
def show(auth: AuthEntity | None, id: int): 
	authority = authority_service.find_by_id(id)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK
	
	
@route.get(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('show-authority')
def show_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized

	authority = authority_service.find_by_user_id(
		id=id, user_id=auth.id
	)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-authority')
def update(auth: AuthEntity | None, id: int):
	validated = authority_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	authority = authority_service.update(
		id=id, validated=validated
	)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.put(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('update-authority')
def update_by_user(auth: AuthEntity, id: int):
	if auth.id is None: raise Unauthorized

	validated = authority_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	authority = authority_service.update_by_user_id(
		id=id, validated=validated, user_id=auth.id
	)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-authority')
def delete(auth: AuthEntity | None, id: int): 
	authority = authority_service.delete(id)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.delete(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('delete-authority')
def delete_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized 

	authority = authority_service.delete_by_user_id(
		id=id, user_id=auth.id
	)
	data = authority_serializer.serialize(authority)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED