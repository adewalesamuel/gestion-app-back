from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.creance.factory import CreanceFactory
from ...core.re.creance.validator import CreanceValidator
from ...core.re.creance.repository import CreanceRepository
from ...core.re.creance.serializer import CreanceSerializer
from ...core.re.creance.service import CreanceService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/creances'
route = Blueprint(
	'creance', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

creance_validator =  CreanceValidator(session=session)
creance_factory = CreanceFactory()
creance_serializer = CreanceSerializer(creance_factory)
creance_service = CreanceService(
	CreanceRepository(
		session,
		creance_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-creance')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		creances, meta = creance_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = creance_serializer.serialize_many(creances)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		creances = creance_service.get_all()
		data = creance_serializer.serialize_many(creances)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-creance')
def store(auth: AuthEntity | None):
	validated = creance_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	creance = creance_service.save(validated)
	data = creance_serializer.serialize(creance)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-creance')
def show(auth: AuthEntity | None, id: int): 
	creance = creance_service.find_by_id(id)
	data = creance_serializer.serialize(creance)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-creance')
def update(auth: AuthEntity | None, id: int):
	validated = creance_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	creance = creance_service.update(
		id=id, validated=validated
	)
	data = creance_serializer.serialize(creance)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-creance')
def delete(auth: AuthEntity | None, id: int): 
	creance = creance_service.delete(id)
	data = creance_serializer.serialize(creance)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED