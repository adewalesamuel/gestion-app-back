from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.permission.factory import PermissionFactory
from ...core.um.permission.validator import PermissionValidator
from ...core.um.permission.repository import PermissionRepository
from ...core.um.permission.serializer import PermissionSerializer
from ...core.um.permission.service import PermissionService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/permissions'
route = Blueprint(
	'permission', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

permission_validator =  PermissionValidator(session=session)
permission_factory = PermissionFactory()
permission_serializer = PermissionSerializer(permission_factory)
permission_service = PermissionService(
	PermissionRepository(
		session,
		permission_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-permission')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		permissions, meta = permission_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = permission_serializer.serialize_many(permissions)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		permissions = permission_service.get_all()
		data = permission_serializer.serialize_many(permissions)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-permission')
def store(auth: AuthEntity | None):
	validated = permission_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	permission = permission_service.save(validated)
	data = permission_serializer.serialize(permission)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-permission')
def show(auth: AuthEntity | None, id: int): 
	permission = permission_service.find_by_id(id)
	data = permission_serializer.serialize(permission)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-permission')
def update(auth: AuthEntity | None, id: int):
	validated = permission_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	permission = permission_service.update(
		id=id, validated=validated
	)
	data = permission_serializer.serialize(permission)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-permission')
def delete(auth: AuthEntity | None, id: int): 
	permission = permission_service.delete(id)
	data = permission_serializer.serialize(permission)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED