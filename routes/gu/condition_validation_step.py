from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.condition_validation_step.factory import ConditionValidationStepFactory
from ...core.gu.condition_validation_step.validator import ConditionValidationStepValidator
from ...core.gu.condition_validation_step.repository import ConditionValidationStepRepository
from ...core.gu.condition_validation_step.serializer import ConditionValidationStepSerializer
from ...core.gu.condition_validation_step.service import ConditionValidationStepService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/condition-validation-steps'
route = Blueprint(
	'condition_validation_step', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

condition_validation_step_validator =  ConditionValidationStepValidator(session=session)
condition_validation_step_factory = ConditionValidationStepFactory()
condition_validation_step_serializer = ConditionValidationStepSerializer(condition_validation_step_factory)
condition_validation_step_service = ConditionValidationStepService(
	ConditionValidationStepRepository(
		session,
		condition_validation_step_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-condition_validation_step')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		condition_validation_steps, meta = condition_validation_step_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = condition_validation_step_serializer.serialize_many(condition_validation_steps)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		condition_validation_steps = condition_validation_step_service.get_all()
		data = condition_validation_step_serializer.serialize_many(condition_validation_steps)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-condition_validation_step')
def store(auth: AuthEntity | None):
	validated = condition_validation_step_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	condition_validation_step = condition_validation_step_service.save(validated)
	data = condition_validation_step_serializer.serialize(condition_validation_step)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-condition_validation_step')
def show(auth: AuthEntity | None, id: int): 
	condition_validation_step = condition_validation_step_service.find_by_id(id)
	data = condition_validation_step_serializer.serialize(condition_validation_step)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-condition_validation_step')
def update(auth: AuthEntity | None, id: int):
	validated = condition_validation_step_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	condition_validation_step = condition_validation_step_service.update(
		id=id, validated=validated
	)
	data = condition_validation_step_serializer.serialize(condition_validation_step)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-condition_validation_step')
def delete(auth: AuthEntity | None, id: int): 
	condition_validation_step = condition_validation_step_service.delete(id)
	data = condition_validation_step_serializer.serialize(condition_validation_step)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED