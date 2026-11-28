from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.navire.factory import NavireFactory
from ...core.in_.navire.validator import NavireValidator
from ...core.in_.navire.repository import NavireRepository
from ...core.in_.navire.serializer import NavireSerializer
from ...core.in_.navire.service import NavireService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/navires'
route = Blueprint(
	'navire', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

navire_validator =  NavireValidator(session=session)
navire_factory = NavireFactory()
navire_serializer = NavireSerializer(navire_factory)
navire_service = NavireService(
	NavireRepository(
		session,
		navire_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-navire')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		navires, meta = navire_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = navire_serializer.serialize_many(navires)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		navires = navire_service.get_all()
		data = navire_serializer.serialize_many(navires)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-navire')
def store(auth: AuthEntity | None):
	validated = navire_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	navire = navire_service.save(validated)
	data = navire_serializer.serialize(navire)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-navire')
def show(auth: AuthEntity | None, id: int): 
	navire = navire_service.find_by_id(id)
	data = navire_serializer.serialize(navire)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-navire')
def update(auth: AuthEntity | None, id: int):
	validated = navire_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	navire = navire_service.update(
		id=id, validated=validated
	)
	data = navire_serializer.serialize(navire)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-navire')
def delete(auth: AuthEntity | None, id: int): 
	navire = navire_service.delete(id)
	data = navire_serializer.serialize(navire)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED