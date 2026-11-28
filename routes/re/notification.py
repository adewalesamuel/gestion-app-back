from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.notification.factory import NotificationFactory
from ...core.re.notification.validator import NotificationValidator
from ...core.re.notification.repository import NotificationRepository
from ...core.re.notification.serializer import NotificationSerializer
from ...core.re.notification.service import NotificationService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/notifications'
route = Blueprint(
	'notification', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

notification_validator =  NotificationValidator(session=session)
notification_factory = NotificationFactory()
notification_serializer = NotificationSerializer(notification_factory)
notification_service = NotificationService(
	NotificationRepository(
		session,
		notification_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-notification')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		notifications, meta = notification_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = notification_serializer.serialize_many(notifications)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		notifications = notification_service.get_all()
		data = notification_serializer.serialize_many(notifications)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-notification')
def store(auth: AuthEntity | None):
	validated = notification_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	notification = notification_service.save(validated)
	data = notification_serializer.serialize(notification)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-notification')
def show(auth: AuthEntity | None, id: int): 
	notification = notification_service.find_by_id(id)
	data = notification_serializer.serialize(notification)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-notification')
def update(auth: AuthEntity | None, id: int):
	validated = notification_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	notification = notification_service.update(
		id=id, validated=validated
	)
	data = notification_serializer.serialize(notification)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-notification')
def delete(auth: AuthEntity | None, id: int): 
	notification = notification_service.delete(id)
	data = notification_serializer.serialize(notification)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED