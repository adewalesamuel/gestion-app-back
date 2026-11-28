from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.coque.factory import CoqueFactory
from ...core.rc.coque.validator import CoqueValidator
from ...core.rc.coque.repository import CoqueRepository
from ...core.rc.coque.serializer import CoqueSerializer
from ...core.rc.coque.service import CoqueService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/coques'
route = Blueprint(
	'coque', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

coque_validator =  CoqueValidator(session=session)
coque_factory = CoqueFactory()
coque_serializer = CoqueSerializer(coque_factory)
coque_service = CoqueService(
	CoqueRepository(
		session,
		coque_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-coque')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		coques, meta = coque_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = coque_serializer.serialize_many(coques)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		coques = coque_service.get_all()
		data = coque_serializer.serialize_many(coques)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-coque')
def store(auth: AuthEntity | None):
	validated = coque_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	coque = coque_service.save(validated)
	data = coque_serializer.serialize(coque)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-coque')
def show(auth: AuthEntity | None, id: int): 
	coque = coque_service.find_by_id(id)
	data = coque_serializer.serialize(coque)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-coque')
def update(auth: AuthEntity | None, id: int):
	validated = coque_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	coque = coque_service.update(
		id=id, validated=validated
	)
	data = coque_serializer.serialize(coque)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-coque')
def delete(auth: AuthEntity | None, id: int): 
	coque = coque_service.delete(id)
	data = coque_serializer.serialize(coque)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED