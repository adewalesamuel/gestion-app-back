from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.non_conformite.factory import NonConformiteFactory
from ...core.in_.non_conformite.validator import NonConformiteValidator
from ...core.in_.non_conformite.repository import NonConformiteRepository
from ...core.in_.non_conformite.serializer import NonConformiteSerializer
from ...core.in_.non_conformite.service import NonConformiteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/non-conformites'
route = Blueprint(
	'non_conformite', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

non_conformite_validator =  NonConformiteValidator(session=session)
non_conformite_factory = NonConformiteFactory()
non_conformite_serializer = NonConformiteSerializer(non_conformite_factory)
non_conformite_service = NonConformiteService(
	NonConformiteRepository(
		session,
		non_conformite_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-non_conformite')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		non_conformites, meta = non_conformite_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = non_conformite_serializer.serialize_many(non_conformites)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		non_conformites = non_conformite_service.get_all()
		data = non_conformite_serializer.serialize_many(non_conformites)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-non_conformite')
def store(auth: AuthEntity | None):
	validated = non_conformite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	non_conformite = non_conformite_service.save(validated)
	data = non_conformite_serializer.serialize(non_conformite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-non_conformite')
def show(auth: AuthEntity | None, id: int): 
	non_conformite = non_conformite_service.find_by_id(id)
	data = non_conformite_serializer.serialize(non_conformite)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-non_conformite')
def update(auth: AuthEntity | None, id: int):
	validated = non_conformite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	non_conformite = non_conformite_service.update(
		id=id, validated=validated
	)
	data = non_conformite_serializer.serialize(non_conformite)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-non_conformite')
def delete(auth: AuthEntity | None, id: int): 
	non_conformite = non_conformite_service.delete(id)
	data = non_conformite_serializer.serialize(non_conformite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED