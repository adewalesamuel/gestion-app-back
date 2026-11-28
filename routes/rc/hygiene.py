from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.hygiene.factory import HygieneFactory
from ...core.rc.hygiene.validator import HygieneValidator
from ...core.rc.hygiene.repository import HygieneRepository
from ...core.rc.hygiene.serializer import HygieneSerializer
from ...core.rc.hygiene.service import HygieneService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/hygienes'
route = Blueprint(
	'hygiene', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

hygiene_validator =  HygieneValidator(session=session)
hygiene_factory = HygieneFactory()
hygiene_serializer = HygieneSerializer(hygiene_factory)
hygiene_service = HygieneService(
	HygieneRepository(
		session,
		hygiene_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-hygiene')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		hygienes, meta = hygiene_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = hygiene_serializer.serialize_many(hygienes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		hygienes = hygiene_service.get_all()
		data = hygiene_serializer.serialize_many(hygienes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-hygiene')
def store(auth: AuthEntity | None):
	validated = hygiene_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	hygiene = hygiene_service.save(validated)
	data = hygiene_serializer.serialize(hygiene)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-hygiene')
def show(auth: AuthEntity | None, id: int): 
	hygiene = hygiene_service.find_by_id(id)
	data = hygiene_serializer.serialize(hygiene)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-hygiene')
def update(auth: AuthEntity | None, id: int):
	validated = hygiene_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	hygiene = hygiene_service.update(
		id=id, validated=validated
	)
	data = hygiene_serializer.serialize(hygiene)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-hygiene')
def delete(auth: AuthEntity | None, id: int): 
	hygiene = hygiene_service.delete(id)
	data = hygiene_serializer.serialize(hygiene)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED