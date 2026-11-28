from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.filiation.factory import FiliationFactory
from ...core.um.filiation.validator import FiliationValidator
from ...core.um.filiation.repository import FiliationRepository
from ...core.um.filiation.serializer import FiliationSerializer
from ...core.um.filiation.service import FiliationService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/filiations'
route = Blueprint(
	'filiation', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

filiation_validator =  FiliationValidator(session=session)
filiation_factory = FiliationFactory()
filiation_serializer = FiliationSerializer(filiation_factory)
filiation_service = FiliationService(
	FiliationRepository(
		session,
		filiation_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-filiation')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		filiations, meta = filiation_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = filiation_serializer.serialize_many(filiations)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		filiations = filiation_service.get_all()
		data = filiation_serializer.serialize_many(filiations)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-filiation')
def store(auth: AuthEntity | None):
	validated = filiation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	filiation = filiation_service.save(validated)
	data = filiation_serializer.serialize(filiation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-filiation')
def show(auth: AuthEntity | None, id: int): 
	filiation = filiation_service.find_by_id(id)
	data = filiation_serializer.serialize(filiation)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-filiation')
def update(auth: AuthEntity | None, id: int):
	validated = filiation_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	filiation = filiation_service.update(
		id=id, validated=validated
	)
	data = filiation_serializer.serialize(filiation)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-filiation')
def delete(auth: AuthEntity | None, id: int): 
	filiation = filiation_service.delete(id)
	data = filiation_serializer.serialize(filiation)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED