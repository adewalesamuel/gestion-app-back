from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.inscription_examen.factory import InscriptionExamenFactory
from ...core.in_.inscription_examen.validator import InscriptionExamenValidator
from ...core.in_.inscription_examen.repository import InscriptionExamenRepository
from ...core.in_.inscription_examen.serializer import InscriptionExamenSerializer
from ...core.in_.inscription_examen.service import InscriptionExamenService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/inscription-examens'
route = Blueprint(
	'inscription_examen', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

inscription_examen_validator =  InscriptionExamenValidator(session=session)
inscription_examen_factory = InscriptionExamenFactory()
inscription_examen_serializer = InscriptionExamenSerializer(inscription_examen_factory)
inscription_examen_service = InscriptionExamenService(
	InscriptionExamenRepository(
		session,
		inscription_examen_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-inscription_examen')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		inscription_examens, meta = inscription_examen_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = inscription_examen_serializer.serialize_many(inscription_examens)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		inscription_examens = inscription_examen_service.get_all()
		data = inscription_examen_serializer.serialize_many(inscription_examens)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-inscription_examen')
def store(auth: AuthEntity | None):
	validated = inscription_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	inscription_examen = inscription_examen_service.save(validated)
	data = inscription_examen_serializer.serialize(inscription_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-inscription_examen')
def show(auth: AuthEntity | None, id: int): 
	inscription_examen = inscription_examen_service.find_by_id(id)
	data = inscription_examen_serializer.serialize(inscription_examen)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-inscription_examen')
def update(auth: AuthEntity | None, id: int):
	validated = inscription_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	inscription_examen = inscription_examen_service.update(
		id=id, validated=validated
	)
	data = inscription_examen_serializer.serialize(inscription_examen)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-inscription_examen')
def delete(auth: AuthEntity | None, id: int): 
	inscription_examen = inscription_examen_service.delete(id)
	data = inscription_examen_serializer.serialize(inscription_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED