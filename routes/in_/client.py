from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.client.factory import ClientFactory
from ...core.in_.client.validator import ClientValidator
from ...core.in_.client.repository import ClientRepository
from ...core.in_.client.serializer import ClientSerializer
from ...core.in_.client.service import ClientService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/clients'
route = Blueprint(
	'client', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

client_validator =  ClientValidator(session=session)
client_factory = ClientFactory()
client_serializer = ClientSerializer(client_factory)
client_service = ClientService(
	ClientRepository(
		session,
		client_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-client')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		clients, meta = client_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = client_serializer.serialize_many(clients)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		clients = client_service.get_all()
		data = client_serializer.serialize_many(clients)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-client')
def store(auth: AuthEntity | None):
	validated = client_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	client = client_service.save(validated)
	data = client_serializer.serialize(client)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-client')
def show(auth: AuthEntity | None, id: int): 
	client = client_service.find_by_id(id)
	data = client_serializer.serialize(client)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-client')
def update(auth: AuthEntity | None, id: int):
	validated = client_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	client = client_service.update(
		id=id, validated=validated
	)
	data = client_serializer.serialize(client)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-client')
def delete(auth: AuthEntity | None, id: int): 
	client = client_service.delete(id)
	data = client_serializer.serialize(client)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED