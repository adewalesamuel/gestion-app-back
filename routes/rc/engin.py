from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.engin.factory import EnginFactory
from ...core.rc.engin.validator import EnginValidator
from ...core.rc.engin.repository import EnginRepository
from ...core.rc.engin.serializer import EnginSerializer
from ...core.rc.engin.service import EnginService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/engins'
route = Blueprint(
	'engin', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

engin_validator =  EnginValidator(session=session)
engin_factory = EnginFactory()
engin_serializer = EnginSerializer(engin_factory)
engin_service = EnginService(
	EnginRepository(
		session,
		engin_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-engin')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		engins, meta = engin_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = engin_serializer.serialize_many(engins)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		engins = engin_service.get_all()
		data = engin_serializer.serialize_many(engins)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-engin')
def store(auth: AuthEntity | None):
	validated = engin_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	engin = engin_service.save(validated)
	data = engin_serializer.serialize(engin)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-engin')
def show(auth: AuthEntity | None, id: int): 
	engin = engin_service.find_by_id(id)
	data = engin_serializer.serialize(engin)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-engin')
def update(auth: AuthEntity | None, id: int):
	validated = engin_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	engin = engin_service.update(
		id=id, validated=validated
	)
	data = engin_serializer.serialize(engin)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-engin')
def delete(auth: AuthEntity | None, id: int): 
	engin = engin_service.delete(id)
	data = engin_serializer.serialize(engin)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED