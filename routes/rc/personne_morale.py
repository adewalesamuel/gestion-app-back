from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.personne_morale.factory import PersonneMoraleFactory
from ...core.rc.personne_morale.validator import PersonneMoraleValidator
from ...core.rc.personne_morale.repository import PersonneMoraleRepository
from ...core.rc.personne_morale.serializer import PersonneMoraleSerializer
from ...core.rc.personne_morale.service import PersonneMoraleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/personne-morales'
route = Blueprint(
	'personne_morale', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

personne_morale_validator =  PersonneMoraleValidator(session=session)
personne_morale_factory = PersonneMoraleFactory()
personne_morale_serializer = PersonneMoraleSerializer(personne_morale_factory)
personne_morale_service = PersonneMoraleService(
	PersonneMoraleRepository(
		session,
		personne_morale_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-personne_morale')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		personne_morales, meta = personne_morale_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = personne_morale_serializer.serialize_many(personne_morales)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		personne_morales = personne_morale_service.get_all()
		data = personne_morale_serializer.serialize_many(personne_morales)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-personne_morale')
def store(auth: AuthEntity | None):
	validated = personne_morale_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	personne_morale = personne_morale_service.save(validated)
	data = personne_morale_serializer.serialize(personne_morale)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-personne_morale')
def show(auth: AuthEntity | None, id: int): 
	personne_morale = personne_morale_service.find_by_id(id)
	data = personne_morale_serializer.serialize(personne_morale)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-personne_morale')
def update(auth: AuthEntity | None, id: int):
	validated = personne_morale_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	personne_morale = personne_morale_service.update(
		id=id, validated=validated
	)
	data = personne_morale_serializer.serialize(personne_morale)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-personne_morale')
def delete(auth: AuthEntity | None, id: int): 
	personne_morale = personne_morale_service.delete(id)
	data = personne_morale_serializer.serialize(personne_morale)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED