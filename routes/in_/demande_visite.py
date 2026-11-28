from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.demande_visite.factory import DemandeVisiteFactory
from ...core.in_.demande_visite.validator import DemandeVisiteValidator
from ...core.in_.demande_visite.repository import DemandeVisiteRepository
from ...core.in_.demande_visite.serializer import DemandeVisiteSerializer
from ...core.in_.demande_visite.service import DemandeVisiteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/demande-visites'
route = Blueprint(
	'demande_visite', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

demande_visite_validator =  DemandeVisiteValidator(session=session)
demande_visite_factory = DemandeVisiteFactory()
demande_visite_serializer = DemandeVisiteSerializer(demande_visite_factory)
demande_visite_service = DemandeVisiteService(
	DemandeVisiteRepository(
		session,
		demande_visite_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-demande_visite')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demande_visites, meta = demande_visite_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = demande_visite_serializer.serialize_many(demande_visites)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demande_visites = demande_visite_service.get_all()
		data = demande_visite_serializer.serialize_many(demande_visites)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-demande_visite')
def store(auth: AuthEntity | None):
	validated = demande_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demande_visite = demande_visite_service.save(validated)
	data = demande_visite_serializer.serialize(demande_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-demande_visite')
def show(auth: AuthEntity | None, id: int): 
	demande_visite = demande_visite_service.find_by_id(id)
	data = demande_visite_serializer.serialize(demande_visite)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-demande_visite')
def update(auth: AuthEntity | None, id: int):
	validated = demande_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demande_visite = demande_visite_service.update(
		id=id, validated=validated
	)
	data = demande_visite_serializer.serialize(demande_visite)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demande_visite')
def delete(auth: AuthEntity | None, id: int): 
	demande_visite = demande_visite_service.delete(id)
	data = demande_visite_serializer.serialize(demande_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED