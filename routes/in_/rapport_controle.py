from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.rapport_controle.factory import RapportControleFactory
from ...core.in_.rapport_controle.validator import RapportControleValidator
from ...core.in_.rapport_controle.repository import RapportControleRepository
from ...core.in_.rapport_controle.serializer import RapportControleSerializer
from ...core.in_.rapport_controle.service import RapportControleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/rapport-controles'
route = Blueprint(
	'rapport_controle', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

rapport_controle_validator =  RapportControleValidator(session=session)
rapport_controle_factory = RapportControleFactory()
rapport_controle_serializer = RapportControleSerializer(rapport_controle_factory)
rapport_controle_service = RapportControleService(
	RapportControleRepository(
		session,
		rapport_controle_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-rapport_controle')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		rapport_controles, meta = rapport_controle_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = rapport_controle_serializer.serialize_many(rapport_controles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		rapport_controles = rapport_controle_service.get_all()
		data = rapport_controle_serializer.serialize_many(rapport_controles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-rapport_controle')
def store(auth: AuthEntity | None):
	validated = rapport_controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	rapport_controle = rapport_controle_service.save(validated)
	data = rapport_controle_serializer.serialize(rapport_controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-rapport_controle')
def show(auth: AuthEntity | None, id: int): 
	rapport_controle = rapport_controle_service.find_by_id(id)
	data = rapport_controle_serializer.serialize(rapport_controle)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-rapport_controle')
def update(auth: AuthEntity | None, id: int):
	validated = rapport_controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	rapport_controle = rapport_controle_service.update(
		id=id, validated=validated
	)
	data = rapport_controle_serializer.serialize(rapport_controle)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-rapport_controle')
def delete(auth: AuthEntity | None, id: int): 
	rapport_controle = rapport_controle_service.delete(id)
	data = rapport_controle_serializer.serialize(rapport_controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED