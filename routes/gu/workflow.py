from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.workflow.factory import WorkflowFactory
from ...core.gu.workflow.validator import WorkflowValidator
from ...core.gu.workflow.repository import WorkflowRepository
from ...core.gu.workflow.serializer import WorkflowSerializer
from ...core.gu.workflow.service import WorkflowService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/workflows'
route = Blueprint(
	'workflow', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

workflow_validator =  WorkflowValidator(session=session)
workflow_factory = WorkflowFactory()
workflow_serializer = WorkflowSerializer(workflow_factory)
workflow_service = WorkflowService(
	WorkflowRepository(
		session,
		workflow_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-workflow')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		workflows, meta = workflow_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = workflow_serializer.serialize_many(workflows)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		workflows = workflow_service.get_all()
		data = workflow_serializer.serialize_many(workflows)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-workflow')
def store(auth: AuthEntity | None):
	validated = workflow_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	workflow = workflow_service.save(validated)
	data = workflow_serializer.serialize(workflow)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-workflow')
def show(auth: AuthEntity | None, id: int): 
	workflow = workflow_service.find_by_id(id)
	data = workflow_serializer.serialize(workflow)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-workflow')
def update(auth: AuthEntity | None, id: int):
	validated = workflow_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	workflow = workflow_service.update(
		id=id, validated=validated
	)
	data = workflow_serializer.serialize(workflow)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-workflow')
def delete(auth: AuthEntity | None, id: int): 
	workflow = workflow_service.delete(id)
	data = workflow_serializer.serialize(workflow)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED