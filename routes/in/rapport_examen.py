from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from .. import config
from ..db import session
from ..constants import MAX_PAGE_SIZE
from ..utils.decorators import user_required#, can, admin_required 
from ..core.rapport_examen.factory import RapportExamenFactory
from ..core.rapport_examen.validator import RapportExamenValidator
from ..core.rapport_examen.repository import RapportExamenRepository
from ..core.rapport_examen.serializer import RapportExamenSerializer
from ..core.rapport_examen.service import RapportExamenService
from ..core.auth.entity import AuthEntity

ENDPOINT = '/rapport-examens'
route = Blueprint(
	'rapport_examen', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

rapport_examen_validator =  RapportExamenValidator(session=session)
rapport_examen_factory = RapportExamenFactory()
rapport_examen_serializer = RapportExamenSerializer(rapport_examen_factory)
rapport_examen_service = RapportExamenService(
	RapportExamenRepository(
		session,
		rapport_examen_factory,
	)
)

@route.get(f'{ENDPOINT}')
# @admin_required
# @can('index-rapport_examen')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		rapport_examens, meta = rapport_examen_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = rapport_examen_serializer.serialize_many(rapport_examens)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		rapport_examens = rapport_examen_service.get_all()
		data = rapport_examen_serializer.serialize_many(rapport_examens)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
# @admin_required
# @can('store-rapport_examen')
def store(auth: AuthEntity | None):
	validated = rapport_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	rapport_examen = rapport_examen_service.save(validated)
	data = rapport_examen_serializer.serialize(rapport_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
# @admin_required
# @can('show-rapport_examen')
def show(auth: AuthEntity | None, id: int): 
	rapport_examen = rapport_examen_service.find_by_id(id)
	data = rapport_examen_serializer.serialize(rapport_examen)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
# @admin_required
# @can('update-rapport_examen')
def update(auth: AuthEntity | None, id: int):
	validated = rapport_examen_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	rapport_examen = rapport_examen_service.update(
		id=id, validated=validated
	)
	data = rapport_examen_serializer.serialize(rapport_examen)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
# @admin_required
# @can('delete-rapport_examen')
def delete(auth: AuthEntity | None, id: int): 
	rapport_examen = rapport_examen_service.delete(id)
	data = rapport_examen_serializer.serialize(rapport_examen)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED