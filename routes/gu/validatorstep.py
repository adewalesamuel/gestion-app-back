from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.validatorstep.factory import ValidatorStepFactory
from ...core.gu.validatorstep.validator import ValidatorStepValidator
from ...core.gu.validatorstep.repository import ValidatorStepRepository
from ...core.gu.validatorstep.serializer import ValidatorStepSerializer
from ...core.gu.validatorstep.service import ValidatorStepService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/validatorsteps'
route = Blueprint(
	'validatorstep', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

validatorstep_validator =  ValidatorStepValidator(session=session)
validatorstep_factory = ValidatorStepFactory()
validatorstep_serializer = ValidatorStepSerializer(validatorstep_factory)
validatorstep_service = ValidatorStepService(
	ValidatorStepRepository(
		session,
		validatorstep_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-validatorstep')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		validatorsteps, meta = validatorstep_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = validatorstep_serializer.serialize_many(validatorsteps)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		validatorsteps = validatorstep_service.get_all()
		data = validatorstep_serializer.serialize_many(validatorsteps)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-validatorstep')
def store(auth: AuthEntity | None):
	validated = validatorstep_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	validatorstep = validatorstep_service.save(validated)
	data = validatorstep_serializer.serialize(validatorstep)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-validatorstep')
def show(auth: AuthEntity | None, id: int): 
	validatorstep = validatorstep_service.find_by_id(id)
	data = validatorstep_serializer.serialize(validatorstep)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-validatorstep')
def update(auth: AuthEntity | None, id: int):
	validated = validatorstep_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	validatorstep = validatorstep_service.update(
		id=id, validated=validated
	)
	data = validatorstep_serializer.serialize(validatorstep)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-validatorstep')
def delete(auth: AuthEntity | None, id: int): 
	validatorstep = validatorstep_service.delete(id)
	data = validatorstep_serializer.serialize(validatorstep)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED