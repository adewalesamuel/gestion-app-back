from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.task.factory import TaskFactory
from ...core.gu.task.validator import TaskValidator
from ...core.gu.task.repository import TaskRepository
from ...core.gu.task.serializer import TaskSerializer
from ...core.gu.task.service import TaskService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/tasks'
route = Blueprint(
	'task', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

task_validator =  TaskValidator(session=session)
task_factory = TaskFactory()
task_serializer = TaskSerializer(task_factory)
task_service = TaskService(
	TaskRepository(
		session,
		task_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-task')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		tasks, meta = task_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = task_serializer.serialize_many(tasks)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		tasks = task_service.get_all()
		data = task_serializer.serialize_many(tasks)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-task')
def store(auth: AuthEntity | None):
	validated = task_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	task = task_service.save(validated)
	data = task_serializer.serialize(task)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-task')
def show(auth: AuthEntity | None, id: int): 
	task = task_service.find_by_id(id)
	data = task_serializer.serialize(task)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-task')
def update(auth: AuthEntity | None, id: int):
	validated = task_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	task = task_service.update(
		id=id, validated=validated
	)
	data = task_serializer.serialize(task)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-task')
def delete(auth: AuthEntity | None, id: int): 
	task = task_service.delete(id)
	data = task_serializer.serialize(task)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED