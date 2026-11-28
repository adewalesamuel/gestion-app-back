from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.config_assignation.factory import ConfigAssignationFactory
from ...core.gu.config_assignation.validator import ConfigAssignationValidator
from ...core.gu.config_assignation.repository import ConfigAssignationRepository
from ...core.gu.config_assignation.serializer import ConfigAssignationSerializer
from ...core.gu.config_assignation.service import ConfigAssignationService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/config-assignations'
route = Blueprint(
	'config_assignation', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

config_assignation_validator =  ConfigAssignationValidator(session=session)
config_assignation_factory = ConfigAssignationFactory()
config_assignation_serializer = ConfigAssignationSerializer(config_assignation_factory)
config_assignation_service = ConfigAssignationService(
	ConfigAssignationRepository(
		session,
		config_assignation_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-config_assignation')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		config_assignations, meta = config_assignation_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = config_assignation_serializer.serialize_many(config_assignations)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		config_assignations = config_assignation_service.get_all()
		data = config_assignation_serializer.serialize_many(config_assignations)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-config_assignation')
def store(auth: AuthEntity | None):
	validated = config_assignation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	config_assignation = config_assignation_service.save(validated)
	data = config_assignation_serializer.serialize(config_assignation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-config_assignation')
def show(auth: AuthEntity | None, id: int): 
	config_assignation = config_assignation_service.find_by_id(id)
	data = config_assignation_serializer.serialize(config_assignation)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-config_assignation')
def update(auth: AuthEntity | None, id: int):
	validated = config_assignation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	config_assignation = config_assignation_service.update(
		id=id, validated=validated
	)
	data = config_assignation_serializer.serialize(config_assignation)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-config_assignation')
def delete(auth: AuthEntity | None, id: int): 
	config_assignation = config_assignation_service.delete(id)
	data = config_assignation_serializer.serialize(config_assignation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED