from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.actif.factory import ActifFactory
from ...core.rc.actif.validator import ActifValidator
from ...core.rc.actif.repository import ActifRepository
from ...core.rc.actif.serializer import ActifSerializer
from ...core.rc.actif.service import ActifService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/actifs'
route = Blueprint(
	'actif', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

actif_validator =  ActifValidator(session=session)
actif_factory = ActifFactory()
actif_serializer = ActifSerializer(actif_factory)
actif_service = ActifService(
	ActifRepository(
		session,
		actif_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-actif')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		actifs, meta = actif_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = actif_serializer.serialize_many(actifs)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		actifs = actif_service.get_all()
		data = actif_serializer.serialize_many(actifs)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-actif')
def store(auth: AuthEntity | None):
	validated = actif_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	actif = actif_service.save(validated)
	data = actif_serializer.serialize(actif)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-actif')
def show(auth: AuthEntity | None, id: int): 
	actif = actif_service.find_by_id(id)
	data = actif_serializer.serialize(actif)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-actif')
def update(auth: AuthEntity | None, id: int):
	validated = actif_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	actif = actif_service.update(
		id=id, validated=validated
	)
	data = actif_serializer.serialize(actif)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-actif')
def delete(auth: AuthEntity | None, id: int): 
	actif = actif_service.delete(id)
	data = actif_serializer.serialize(actif)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED