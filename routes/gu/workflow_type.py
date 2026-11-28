from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.workflow_type.factory import WorkflowTypeFactory
from ...core.gu.workflow_type.validator import WorkflowTypeValidator
from ...core.gu.workflow_type.repository import WorkflowTypeRepository
from ...core.gu.workflow_type.serializer import WorkflowTypeSerializer
from ...core.gu.workflow_type.service import WorkflowTypeService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/workflow-types'
route = Blueprint(
	'workflow_type', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

workflow_type_validator =  WorkflowTypeValidator(session=session)
workflow_type_factory = WorkflowTypeFactory()
workflow_type_serializer = WorkflowTypeSerializer(workflow_type_factory)
workflow_type_service = WorkflowTypeService(
	WorkflowTypeRepository(
		session,
		workflow_type_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-workflow_type')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		workflow_types, meta = workflow_type_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = workflow_type_serializer.serialize_many(workflow_types)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		workflow_types = workflow_type_service.get_all()
		data = workflow_type_serializer.serialize_many(workflow_types)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-workflow_type')
def store(auth: AuthEntity | None):
	validated = workflow_type_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	workflow_type = workflow_type_service.save(validated)
	data = workflow_type_serializer.serialize(workflow_type)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-workflow_type')
def show(auth: AuthEntity | None, id: int): 
	workflow_type = workflow_type_service.find_by_id(id)
	data = workflow_type_serializer.serialize(workflow_type)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-workflow_type')
def update(auth: AuthEntity | None, id: int):
	validated = workflow_type_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	workflow_type = workflow_type_service.update(
		id=id, validated=validated
	)
	data = workflow_type_serializer.serialize(workflow_type)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-workflow_type')
def delete(auth: AuthEntity | None, id: int): 
	workflow_type = workflow_type_service.delete(id)
	data = workflow_type_serializer.serialize(workflow_type)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED