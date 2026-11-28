from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.permis.factory import PermisFactory
from ...core.in_.permis.validator import PermisValidator
from ...core.in_.permis.repository import PermisRepository
from ...core.in_.permis.serializer import PermisSerializer
from ...core.in_.permis.service import PermisService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/permiss'
route = Blueprint(
	'permis', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

permis_validator =  PermisValidator(session=session)
permis_factory = PermisFactory()
permis_serializer = PermisSerializer(permis_factory)
permis_service = PermisService(
	PermisRepository(
		session,
		permis_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-permis')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		permiss, meta = permis_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = permis_serializer.serialize_many(permiss)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		permiss = permis_service.get_all()
		data = permis_serializer.serialize_many(permiss)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-permis')
def store(auth: AuthEntity | None):
	validated = permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	permis = permis_service.save(validated)
	data = permis_serializer.serialize(permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-permis')
def show(auth: AuthEntity | None, id: int): 
	permis = permis_service.find_by_id(id)
	data = permis_serializer.serialize(permis)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-permis')
def update(auth: AuthEntity | None, id: int):
	validated = permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	permis = permis_service.update(
		id=id, validated=validated
	)
	data = permis_serializer.serialize(permis)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-permis')
def delete(auth: AuthEntity | None, id: int): 
	permis = permis_service.delete(id)
	data = permis_serializer.serialize(permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED