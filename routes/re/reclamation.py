from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.reclamation.factory import ReclamationFactory
from ...core.re.reclamation.validator import ReclamationValidator
from ...core.re.reclamation.repository import ReclamationRepository
from ...core.re.reclamation.serializer import ReclamationSerializer
from ...core.re.reclamation.service import ReclamationService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/reclamations'
route = Blueprint(
	'reclamation', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

reclamation_validator =  ReclamationValidator(session=session)
reclamation_factory = ReclamationFactory()
reclamation_serializer = ReclamationSerializer(reclamation_factory)
reclamation_service = ReclamationService(
	ReclamationRepository(
		session,
		reclamation_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-reclamation')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		reclamations, meta = reclamation_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = reclamation_serializer.serialize_many(reclamations)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		reclamations = reclamation_service.get_all()
		data = reclamation_serializer.serialize_many(reclamations)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-reclamation')
def store(auth: AuthEntity | None):
	validated = reclamation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	reclamation = reclamation_service.save(validated)
	data = reclamation_serializer.serialize(reclamation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-reclamation')
def show(auth: AuthEntity | None, id: int): 
	reclamation = reclamation_service.find_by_id(id)
	data = reclamation_serializer.serialize(reclamation)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-reclamation')
def update(auth: AuthEntity | None, id: int):
	validated = reclamation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	reclamation = reclamation_service.update(
		id=id, validated=validated
	)
	data = reclamation_serializer.serialize(reclamation)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-reclamation')
def delete(auth: AuthEntity | None, id: int): 
	reclamation = reclamation_service.delete(id)
	data = reclamation_serializer.serialize(reclamation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED