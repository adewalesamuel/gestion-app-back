from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.step.factory import StepFactory
from ...core.gu.step.validator import StepValidator
from ...core.gu.step.repository import StepRepository
from ...core.gu.step.serializer import StepSerializer
from ...core.gu.step.service import StepService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/steps'
route = Blueprint(
	'step', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

step_validator =  StepValidator(session=session)
step_factory = StepFactory()
step_serializer = StepSerializer(step_factory)
step_service = StepService(
	StepRepository(
		session,
		step_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-step')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		steps, meta = step_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = step_serializer.serialize_many(steps)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		steps = step_service.get_all()
		data = step_serializer.serialize_many(steps)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-step')
def store(auth: AuthEntity | None):
	validated = step_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	step = step_service.save(validated)
	data = step_serializer.serialize(step)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-step')
def show(auth: AuthEntity | None, id: int): 
	step = step_service.find_by_id(id)
	data = step_serializer.serialize(step)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-step')
def update(auth: AuthEntity | None, id: int):
	validated = step_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	step = step_service.update(
		id=id, validated=validated
	)
	data = step_serializer.serialize(step)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-step')
def delete(auth: AuthEntity | None, id: int): 
	step = step_service.delete(id)
	data = step_serializer.serialize(step)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED