from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.examen.factory import ExamenFactory
from ...core.in_.examen.validator import ExamenValidator
from ...core.in_.examen.repository import ExamenRepository
from ...core.in_.examen.serializer import ExamenSerializer
from ...core.in_.examen.service import ExamenService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/examens'
route = Blueprint(
	'examen', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

examen_validator =  ExamenValidator(session=session)
examen_factory = ExamenFactory()
examen_serializer = ExamenSerializer(examen_factory)
examen_service = ExamenService(
	ExamenRepository(
		session,
		examen_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-examen')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		examens, meta = examen_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = examen_serializer.serialize_many(examens)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		examens = examen_service.get_all()
		data = examen_serializer.serialize_many(examens)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-examen')
def store(auth: AuthEntity | None):
	validated = examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	examen = examen_service.save(validated)
	data = examen_serializer.serialize(examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-examen')
def show(auth: AuthEntity | None, id: int): 
	examen = examen_service.find_by_id(id)
	data = examen_serializer.serialize(examen)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-examen')
def update(auth: AuthEntity | None, id: int):
	validated = examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	examen = examen_service.update(
		id=id, validated=validated
	)
	data = examen_serializer.serialize(examen)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-examen')
def delete(auth: AuthEntity | None, id: int): 
	examen = examen_service.delete(id)
	data = examen_serializer.serialize(examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED