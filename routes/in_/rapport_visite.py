from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.rapport_visite.factory import RapportVisiteFactory
from ...core.in_.rapport_visite.validator import RapportVisiteValidator
from ...core.in_.rapport_visite.repository import RapportVisiteRepository
from ...core.in_.rapport_visite.serializer import RapportVisiteSerializer
from ...core.in_.rapport_visite.service import RapportVisiteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/rapport-visites'
route = Blueprint(
	'rapport_visite', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

rapport_visite_validator =  RapportVisiteValidator(session=session)
rapport_visite_factory = RapportVisiteFactory()
rapport_visite_serializer = RapportVisiteSerializer(rapport_visite_factory)
rapport_visite_service = RapportVisiteService(
	RapportVisiteRepository(
		session,
		rapport_visite_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-rapport_visite')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		rapport_visites, meta = rapport_visite_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = rapport_visite_serializer.serialize_many(rapport_visites)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		rapport_visites = rapport_visite_service.get_all()
		data = rapport_visite_serializer.serialize_many(rapport_visites)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-rapport_visite')
def store(auth: AuthEntity | None):
	validated = rapport_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	rapport_visite = rapport_visite_service.save(validated)
	data = rapport_visite_serializer.serialize(rapport_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-rapport_visite')
def show(auth: AuthEntity | None, id: int): 
	rapport_visite = rapport_visite_service.find_by_id(id)
	data = rapport_visite_serializer.serialize(rapport_visite)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-rapport_visite')
def update(auth: AuthEntity | None, id: int):
	validated = rapport_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	rapport_visite = rapport_visite_service.update(
		id=id, validated=validated
	)
	data = rapport_visite_serializer.serialize(rapport_visite)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-rapport_visite')
def delete(auth: AuthEntity | None, id: int): 
	rapport_visite = rapport_visite_service.delete(id)
	data = rapport_visite_serializer.serialize(rapport_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED