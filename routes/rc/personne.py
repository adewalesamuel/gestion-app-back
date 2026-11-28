from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.personne.factory import PersonneFactory
from ...core.rc.personne.validator import PersonneValidator
from ...core.rc.personne.repository import PersonneRepository
from ...core.rc.personne.serializer import PersonneSerializer
from ...core.rc.personne.service import PersonneService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/personnes'
route = Blueprint(
	'personne', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

personne_validator =  PersonneValidator(session=session)
personne_factory = PersonneFactory()
personne_serializer = PersonneSerializer(personne_factory)
personne_service = PersonneService(
	PersonneRepository(
		session,
		personne_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-personne')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		personnes, meta = personne_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = personne_serializer.serialize_many(personnes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		personnes = personne_service.get_all()
		data = personne_serializer.serialize_many(personnes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-personne')
def store(auth: AuthEntity | None):
	validated = personne_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	personne = personne_service.save(validated)
	data = personne_serializer.serialize(personne)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-personne')
def show(auth: AuthEntity | None, id: int): 
	personne = personne_service.find_by_id(id)
	data = personne_serializer.serialize(personne)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-personne')
def update(auth: AuthEntity | None, id: int):
	validated = personne_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	personne = personne_service.update(
		id=id, validated=validated
	)
	data = personne_serializer.serialize(personne)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-personne')
def delete(auth: AuthEntity | None, id: int): 
	personne = personne_service.delete(id)
	data = personne_serializer.serialize(personne)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED