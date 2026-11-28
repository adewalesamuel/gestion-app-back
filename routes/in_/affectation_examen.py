from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.affectation_examen.factory import AffectationExamenFactory
from ...core.in_.affectation_examen.validator import AffectationExamenValidator
from ...core.in_.affectation_examen.repository import AffectationExamenRepository
from ...core.in_.affectation_examen.serializer import AffectationExamenSerializer
from ...core.in_.affectation_examen.service import AffectationExamenService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/affectation-examens'
route = Blueprint(
	'affectation_examen', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

affectation_examen_validator =  AffectationExamenValidator(session=session)
affectation_examen_factory = AffectationExamenFactory()
affectation_examen_serializer = AffectationExamenSerializer(affectation_examen_factory)
affectation_examen_service = AffectationExamenService(
	AffectationExamenRepository(
		session,
		affectation_examen_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-affectation_examen')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		affectation_examens, meta = affectation_examen_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = affectation_examen_serializer.serialize_many(affectation_examens)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		affectation_examens = affectation_examen_service.get_all()
		data = affectation_examen_serializer.serialize_many(affectation_examens)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-affectation_examen')
def store(auth: AuthEntity | None):
	validated = affectation_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	affectation_examen = affectation_examen_service.save(validated)
	data = affectation_examen_serializer.serialize(affectation_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-affectation_examen')
def show(auth: AuthEntity | None, id: int): 
	affectation_examen = affectation_examen_service.find_by_id(id)
	data = affectation_examen_serializer.serialize(affectation_examen)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-affectation_examen')
def update(auth: AuthEntity | None, id: int):
	validated = affectation_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	affectation_examen = affectation_examen_service.update(
		id=id, validated=validated
	)
	data = affectation_examen_serializer.serialize(affectation_examen)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-affectation_examen')
def delete(auth: AuthEntity | None, id: int): 
	affectation_examen = affectation_examen_service.delete(id)
	data = affectation_examen_serializer.serialize(affectation_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED