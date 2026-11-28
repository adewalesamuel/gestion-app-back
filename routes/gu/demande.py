from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.demande.factory import DemandeFactory
from ...core.gu.demande.validator import DemandeValidator
from ...core.gu.demande.repository import DemandeRepository
from ...core.gu.demande.serializer import DemandeSerializer
from ...core.gu.demande.service import DemandeService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/demandes'
route = Blueprint(
	'demande', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

demande_validator =  DemandeValidator(session=session)
demande_factory = DemandeFactory()
demande_serializer = DemandeSerializer(demande_factory)
demande_service = DemandeService(
	DemandeRepository(
		session,
		demande_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-demande')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demandes, meta = demande_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = demande_serializer.serialize_many(demandes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demandes = demande_service.get_all()
		data = demande_serializer.serialize_many(demandes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.get(f'/user{ENDPOINT}')
@user_required
# @can('index-demande')
def index_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demandes, meta = demande_service.get_paginated_by_user_id(
			user_id=auth.id, page=page, page_size=MAX_PAGE_SIZE
		)
		data = demande_serializer.serialize_many(demandes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demandes = demande_service.get_all_by_user_id(auth.id)
		data = demande_serializer.serialize_many(demandes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-demande')
def store(auth: AuthEntity | None):
	validated = demande_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demande = demande_service.save(validated)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED
	
	
@route.post(f'/user{ENDPOINT}')
@user_required
# @can('store-demande')
def store_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	validated = demande_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demande = demande_service.save_by_user_id(
		validated, user_id=auth.id
	)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-demande')
def show(auth: AuthEntity | None, id: int): 
	demande = demande_service.find_by_id(id)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK
	
	
@route.get(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('show-demande')
def show_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized

	demande = demande_service.find_by_user_id(
		id=id, user_id=auth.id
	)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-demande')
def update(auth: AuthEntity | None, id: int):
	validated = demande_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demande = demande_service.update(
		id=id, validated=validated
	)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.put(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('update-demande')
def update_by_user(auth: AuthEntity, id: int):
	if auth.id is None: raise Unauthorized

	validated = demande_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demande = demande_service.update_by_user_id(
		id=id, validated=validated, user_id=auth.id
	)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demande')
def delete(auth: AuthEntity | None, id: int): 
	demande = demande_service.delete(id)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.delete(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demande')
def delete_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized 

	demande = demande_service.delete_by_user_id(
		id=id, user_id=auth.id
	)
	data = demande_serializer.serialize(demande)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED