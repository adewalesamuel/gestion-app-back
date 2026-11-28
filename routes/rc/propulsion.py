from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.propulsion.factory import PropulsionFactory
from ...core.rc.propulsion.validator import PropulsionValidator
from ...core.rc.propulsion.repository import PropulsionRepository
from ...core.rc.propulsion.serializer import PropulsionSerializer
from ...core.rc.propulsion.service import PropulsionService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/propulsions'
route = Blueprint(
	'propulsion', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

propulsion_validator =  PropulsionValidator(session=session)
propulsion_factory = PropulsionFactory()
propulsion_serializer = PropulsionSerializer(propulsion_factory)
propulsion_service = PropulsionService(
	PropulsionRepository(
		session,
		propulsion_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-propulsion')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		propulsions, meta = propulsion_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = propulsion_serializer.serialize_many(propulsions)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		propulsions = propulsion_service.get_all()
		data = propulsion_serializer.serialize_many(propulsions)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-propulsion')
def store(auth: AuthEntity | None):
	validated = propulsion_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	propulsion = propulsion_service.save(validated)
	data = propulsion_serializer.serialize(propulsion)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-propulsion')
def show(auth: AuthEntity | None, id: int): 
	propulsion = propulsion_service.find_by_id(id)
	data = propulsion_serializer.serialize(propulsion)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-propulsion')
def update(auth: AuthEntity | None, id: int):
	validated = propulsion_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	propulsion = propulsion_service.update(
		id=id, validated=validated
	)
	data = propulsion_serializer.serialize(propulsion)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-propulsion')
def delete(auth: AuthEntity | None, id: int): 
	propulsion = propulsion_service.delete(id)
	data = propulsion_serializer.serialize(propulsion)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED