from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.representant.factory import RepresentantFactory
from ...core.rc.representant.validator import RepresentantValidator
from ...core.rc.representant.repository import RepresentantRepository
from ...core.rc.representant.serializer import RepresentantSerializer
from ...core.rc.representant.service import RepresentantService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/representants'
route = Blueprint(
	'representant', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

representant_validator =  RepresentantValidator(session=session)
representant_factory = RepresentantFactory()
representant_serializer = RepresentantSerializer(representant_factory)
representant_service = RepresentantService(
	RepresentantRepository(
		session,
		representant_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-representant')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		representants, meta = representant_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = representant_serializer.serialize_many(representants)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		representants = representant_service.get_all()
		data = representant_serializer.serialize_many(representants)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-representant')
def store(auth: AuthEntity | None):
	validated = representant_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	representant = representant_service.save(validated)
	data = representant_serializer.serialize(representant)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-representant')
def show(auth: AuthEntity | None, id: int): 
	representant = representant_service.find_by_id(id)
	data = representant_serializer.serialize(representant)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-representant')
def update(auth: AuthEntity | None, id: int):
	validated = representant_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	representant = representant_service.update(
		id=id, validated=validated
	)
	data = representant_serializer.serialize(representant)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-representant')
def delete(auth: AuthEntity | None, id: int): 
	representant = representant_service.delete(id)
	data = representant_serializer.serialize(representant)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED