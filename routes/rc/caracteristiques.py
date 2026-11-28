from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.caracteristiques.factory import CaracteristiquesFactory
from ...core.rc.caracteristiques.validator import CaracteristiquesValidator
from ...core.rc.caracteristiques.repository import CaracteristiquesRepository
from ...core.rc.caracteristiques.serializer import CaracteristiquesSerializer
from ...core.rc.caracteristiques.service import CaracteristiquesService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/caracteristiquess'
route = Blueprint(
	'caracteristiques', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

caracteristiques_validator =  CaracteristiquesValidator(session=session)
caracteristiques_factory = CaracteristiquesFactory()
caracteristiques_serializer = CaracteristiquesSerializer(caracteristiques_factory)
caracteristiques_service = CaracteristiquesService(
	CaracteristiquesRepository(
		session,
		caracteristiques_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-caracteristiques')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		caracteristiquess, meta = caracteristiques_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = caracteristiques_serializer.serialize_many(caracteristiquess)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		caracteristiquess = caracteristiques_service.get_all()
		data = caracteristiques_serializer.serialize_many(caracteristiquess)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-caracteristiques')
def store(auth: AuthEntity | None):
	validated = caracteristiques_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	caracteristiques = caracteristiques_service.save(validated)
	data = caracteristiques_serializer.serialize(caracteristiques)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-caracteristiques')
def show(auth: AuthEntity | None, id: int): 
	caracteristiques = caracteristiques_service.find_by_id(id)
	data = caracteristiques_serializer.serialize(caracteristiques)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-caracteristiques')
def update(auth: AuthEntity | None, id: int):
	validated = caracteristiques_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	caracteristiques = caracteristiques_service.update(
		id=id, validated=validated
	)
	data = caracteristiques_serializer.serialize(caracteristiques)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-caracteristiques')
def delete(auth: AuthEntity | None, id: int): 
	caracteristiques = caracteristiques_service.delete(id)
	data = caracteristiques_serializer.serialize(caracteristiques)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED