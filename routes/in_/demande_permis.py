from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.demande_permis.factory import DemandePermisFactory
from ...core.in_.demande_permis.validator import DemandePermisValidator
from ...core.in_.demande_permis.repository import DemandePermisRepository
from ...core.in_.demande_permis.serializer import DemandePermisSerializer
from ...core.in_.demande_permis.service import DemandePermisService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/demande-permiss'
route = Blueprint(
	'demande_permis', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

demande_permis_validator =  DemandePermisValidator(session=session)
demande_permis_factory = DemandePermisFactory()
demande_permis_serializer = DemandePermisSerializer(demande_permis_factory)
demande_permis_service = DemandePermisService(
	DemandePermisRepository(
		session,
		demande_permis_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-demande_permis')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demande_permiss, meta = demande_permis_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = demande_permis_serializer.serialize_many(demande_permiss)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demande_permiss = demande_permis_service.get_all()
		data = demande_permis_serializer.serialize_many(demande_permiss)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-demande_permis')
def store(auth: AuthEntity | None):
	validated = demande_permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demande_permis = demande_permis_service.save(validated)
	data = demande_permis_serializer.serialize(demande_permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-demande_permis')
def show(auth: AuthEntity | None, id: int): 
	demande_permis = demande_permis_service.find_by_id(id)
	data = demande_permis_serializer.serialize(demande_permis)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-demande_permis')
def update(auth: AuthEntity | None, id: int):
	validated = demande_permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demande_permis = demande_permis_service.update(
		id=id, validated=validated
	)
	data = demande_permis_serializer.serialize(demande_permis)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demande_permis')
def delete(auth: AuthEntity | None, id: int): 
	demande_permis = demande_permis_service.delete(id)
	data = demande_permis_serializer.serialize(demande_permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED