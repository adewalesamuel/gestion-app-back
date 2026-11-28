from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.classification.factory import ClassificationFactory
from ...core.rc.classification.validator import ClassificationValidator
from ...core.rc.classification.repository import ClassificationRepository
from ...core.rc.classification.serializer import ClassificationSerializer
from ...core.rc.classification.service import ClassificationService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/classifications'
route = Blueprint(
	'classification', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

classification_validator =  ClassificationValidator(session=session)
classification_factory = ClassificationFactory()
classification_serializer = ClassificationSerializer(classification_factory)
classification_service = ClassificationService(
	ClassificationRepository(
		session,
		classification_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-classification')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		classifications, meta = classification_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = classification_serializer.serialize_many(classifications)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		classifications = classification_service.get_all()
		data = classification_serializer.serialize_many(classifications)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-classification')
def store(auth: AuthEntity | None):
	validated = classification_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	classification = classification_service.save(validated)
	data = classification_serializer.serialize(classification)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-classification')
def show(auth: AuthEntity | None, id: int): 
	classification = classification_service.find_by_id(id)
	data = classification_serializer.serialize(classification)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-classification')
def update(auth: AuthEntity | None, id: int):
	validated = classification_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	classification = classification_service.update(
		id=id, validated=validated
	)
	data = classification_serializer.serialize(classification)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-classification')
def delete(auth: AuthEntity | None, id: int): 
	classification = classification_service.delete(id)
	data = classification_serializer.serialize(classification)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED