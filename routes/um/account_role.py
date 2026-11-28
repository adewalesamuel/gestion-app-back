from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.account_role.factory import AccountRoleFactory
from ...core.um.account_role.validator import AccountRoleValidator
from ...core.um.account_role.repository import AccountRoleRepository
from ...core.um.account_role.serializer import AccountRoleSerializer
from ...core.um.account_role.service import AccountRoleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/account-roles'
route = Blueprint(
	'account_role', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

account_role_validator =  AccountRoleValidator(session=session)
account_role_factory = AccountRoleFactory()
account_role_serializer = AccountRoleSerializer(account_role_factory)
account_role_service = AccountRoleService(
	AccountRoleRepository(
		session,
		account_role_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-account_role')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		account_roles, meta = account_role_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = account_role_serializer.serialize_many(account_roles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		account_roles = account_role_service.get_all()
		data = account_role_serializer.serialize_many(account_roles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.get(f'/user{ENDPOINT}')
@user_required
# @can('index-account_role')
def index_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		account_roles, meta = account_role_service.get_paginated_by_user_id(
			user_id=auth.id, page=page, page_size=MAX_PAGE_SIZE
		)
		data = account_role_serializer.serialize_many(account_roles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		account_roles = account_role_service.get_all_by_user_id(auth.id)
		data = account_role_serializer.serialize_many(account_roles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-account_role')
def store(auth: AuthEntity | None):
	validated = account_role_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	account_role = account_role_service.save(validated)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED
	
	
@route.post(f'/user{ENDPOINT}')
@user_required
# @can('store-account_role')
def store_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	validated = account_role_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	account_role = account_role_service.save_by_user_id(
		validated, user_id=auth.id
	)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-account_role')
def show(auth: AuthEntity | None, id: int): 
	account_role = account_role_service.find_by_id(id)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK
	
	
@route.get(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('show-account_role')
def show_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized

	account_role = account_role_service.find_by_user_id(
		id=id, user_id=auth.id
	)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-account_role')
def update(auth: AuthEntity | None, id: int):
	validated = account_role_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	account_role = account_role_service.update(
		id=id, validated=validated
	)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.put(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('update-account_role')
def update_by_user(auth: AuthEntity, id: int):
	if auth.id is None: raise Unauthorized

	validated = account_role_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	account_role = account_role_service.update_by_user_id(
		id=id, validated=validated, user_id=auth.id
	)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-account_role')
def delete(auth: AuthEntity | None, id: int): 
	account_role = account_role_service.delete(id)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.delete(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('delete-account_role')
def delete_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized 

	account_role = account_role_service.delete_by_user_id(
		id=id, user_id=auth.id
	)
	data = account_role_serializer.serialize(account_role)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED