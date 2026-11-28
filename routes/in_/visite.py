from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.visite.factory import VisiteFactory
from ...core.in_.visite.validator import VisiteValidator
from ...core.in_.visite.repository import VisiteRepository
from ...core.in_.visite.serializer import VisiteSerializer
from ...core.in_.visite.service import VisiteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/visites'
route = Blueprint(
	'visite', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

visite_validator =  VisiteValidator(session=session)
visite_factory = VisiteFactory()
visite_serializer = VisiteSerializer(visite_factory)
visite_service = VisiteService(
	VisiteRepository(
		session,
		visite_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-visite')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		visites, meta = visite_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = visite_serializer.serialize_many(visites)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		visites = visite_service.get_all()
		data = visite_serializer.serialize_many(visites)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-visite')
def store(auth: AuthEntity | None):
	validated = visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	visite = visite_service.save(validated)
	data = visite_serializer.serialize(visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-visite')
def show(auth: AuthEntity | None, id: int): 
	visite = visite_service.find_by_id(id)
	data = visite_serializer.serialize(visite)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-visite')
def update(auth: AuthEntity | None, id: int):
	validated = visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	visite = visite_service.update(
		id=id, validated=validated
	)
	data = visite_serializer.serialize(visite)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-visite')
def delete(auth: AuthEntity | None, id: int): 
	visite = visite_service.delete(id)
	data = visite_serializer.serialize(visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED