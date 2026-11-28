from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.suivi_workflow.factory import SuiviWorkflowFactory
from ...core.re.suivi_workflow.validator import SuiviWorkflowValidator
from ...core.re.suivi_workflow.repository import SuiviWorkflowRepository
from ...core.re.suivi_workflow.serializer import SuiviWorkflowSerializer
from ...core.re.suivi_workflow.service import SuiviWorkflowService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/suivi-workflows'
route = Blueprint(
	'suivi_workflow', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

suivi_workflow_validator =  SuiviWorkflowValidator(session=session)
suivi_workflow_factory = SuiviWorkflowFactory()
suivi_workflow_serializer = SuiviWorkflowSerializer(suivi_workflow_factory)
suivi_workflow_service = SuiviWorkflowService(
	SuiviWorkflowRepository(
		session,
		suivi_workflow_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-suivi_workflow')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		suivi_workflows, meta = suivi_workflow_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = suivi_workflow_serializer.serialize_many(suivi_workflows)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		suivi_workflows = suivi_workflow_service.get_all()
		data = suivi_workflow_serializer.serialize_many(suivi_workflows)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-suivi_workflow')
def store(auth: AuthEntity | None):
	validated = suivi_workflow_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	suivi_workflow = suivi_workflow_service.save(validated)
	data = suivi_workflow_serializer.serialize(suivi_workflow)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-suivi_workflow')
def show(auth: AuthEntity | None, id: int): 
	suivi_workflow = suivi_workflow_service.find_by_id(id)
	data = suivi_workflow_serializer.serialize(suivi_workflow)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-suivi_workflow')
def update(auth: AuthEntity | None, id: int):
	validated = suivi_workflow_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	suivi_workflow = suivi_workflow_service.update(
		id=id, validated=validated
	)
	data = suivi_workflow_serializer.serialize(suivi_workflow)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-suivi_workflow')
def delete(auth: AuthEntity | None, id: int): 
	suivi_workflow = suivi_workflow_service.delete(id)
	data = suivi_workflow_serializer.serialize(suivi_workflow)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED