from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.eleve.factory import EleveFactory
from ...core.in_.eleve.validator import EleveValidator
from ...core.in_.eleve.repository import EleveRepository
from ...core.in_.eleve.serializer import EleveSerializer
from ...core.in_.eleve.service import EleveService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/eleves'
route = Blueprint(
	'eleve', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

eleve_validator =  EleveValidator(session=session)
eleve_factory = EleveFactory()
eleve_serializer = EleveSerializer(eleve_factory)
eleve_service = EleveService(
	EleveRepository(
		session,
		eleve_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-eleve')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		eleves, meta = eleve_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = eleve_serializer.serialize_many(eleves)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		eleves = eleve_service.get_all()
		data = eleve_serializer.serialize_many(eleves)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-eleve')
def store(auth: AuthEntity | None):
	validated = eleve_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	eleve = eleve_service.save(validated)
	data = eleve_serializer.serialize(eleve)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-eleve')
def show(auth: AuthEntity | None, id: int): 
	eleve = eleve_service.find_by_id(id)
	data = eleve_serializer.serialize(eleve)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-eleve')
def update(auth: AuthEntity | None, id: int):
	validated = eleve_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	eleve = eleve_service.update(
		id=id, validated=validated
	)
	data = eleve_serializer.serialize(eleve)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-eleve')
def delete(auth: AuthEntity | None, id: int): 
	eleve = eleve_service.delete(id)
	data = eleve_serializer.serialize(eleve)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED