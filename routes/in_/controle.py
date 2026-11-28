from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.controle.factory import ControleFactory
from ...core.in_.controle.validator import ControleValidator
from ...core.in_.controle.repository import ControleRepository
from ...core.in_.controle.serializer import ControleSerializer
from ...core.in_.controle.service import ControleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/controles'
route = Blueprint(
	'controle', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

controle_validator =  ControleValidator(session=session)
controle_factory = ControleFactory()
controle_serializer = ControleSerializer(controle_factory)
controle_service = ControleService(
	ControleRepository(
		session,
		controle_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-controle')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		controles, meta = controle_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = controle_serializer.serialize_many(controles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		controles = controle_service.get_all()
		data = controle_serializer.serialize_many(controles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-controle')
def store(auth: AuthEntity | None):
	validated = controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	controle = controle_service.save(validated)
	data = controle_serializer.serialize(controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-controle')
def show(auth: AuthEntity | None, id: int): 
	controle = controle_service.find_by_id(id)
	data = controle_serializer.serialize(controle)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-controle')
def update(auth: AuthEntity | None, id: int):
	validated = controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	controle = controle_service.update(
		id=id, validated=validated
	)
	data = controle_serializer.serialize(controle)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-controle')
def delete(auth: AuthEntity | None, id: int): 
	controle = controle_service.delete(id)
	data = controle_serializer.serialize(controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED