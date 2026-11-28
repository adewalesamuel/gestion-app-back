from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.masse_salariale.factory import MasseSalarialeFactory
from ...core.rc.masse_salariale.validator import MasseSalarialeValidator
from ...core.rc.masse_salariale.repository import MasseSalarialeRepository
from ...core.rc.masse_salariale.serializer import MasseSalarialeSerializer
from ...core.rc.masse_salariale.service import MasseSalarialeService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/masse-salariales'
route = Blueprint(
	'masse_salariale', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

masse_salariale_validator =  MasseSalarialeValidator(session=session)
masse_salariale_factory = MasseSalarialeFactory()
masse_salariale_serializer = MasseSalarialeSerializer(masse_salariale_factory)
masse_salariale_service = MasseSalarialeService(
	MasseSalarialeRepository(
		session,
		masse_salariale_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-masse_salariale')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		masse_salariales, meta = masse_salariale_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = masse_salariale_serializer.serialize_many(masse_salariales)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		masse_salariales = masse_salariale_service.get_all()
		data = masse_salariale_serializer.serialize_many(masse_salariales)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-masse_salariale')
def store(auth: AuthEntity | None):
	validated = masse_salariale_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	masse_salariale = masse_salariale_service.save(validated)
	data = masse_salariale_serializer.serialize(masse_salariale)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-masse_salariale')
def show(auth: AuthEntity | None, id: int): 
	masse_salariale = masse_salariale_service.find_by_id(id)
	data = masse_salariale_serializer.serialize(masse_salariale)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-masse_salariale')
def update(auth: AuthEntity | None, id: int):
	validated = masse_salariale_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	masse_salariale = masse_salariale_service.update(
		id=id, validated=validated
	)
	data = masse_salariale_serializer.serialize(masse_salariale)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-masse_salariale')
def delete(auth: AuthEntity | None, id: int): 
	masse_salariale = masse_salariale_service.delete(id)
	data = masse_salariale_serializer.serialize(masse_salariale)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED