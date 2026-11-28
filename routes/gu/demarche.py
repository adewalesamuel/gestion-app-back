from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.demarche.factory import DemarcheFactory
from ...core.gu.demarche.validator import DemarcheValidator
from ...core.gu.demarche.repository import DemarcheRepository
from ...core.gu.demarche.serializer import DemarcheSerializer
from ...core.gu.demarche.service import DemarcheService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/demarches'
route = Blueprint(
	'demarche', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

demarche_validator =  DemarcheValidator(session=session)
demarche_factory = DemarcheFactory()
demarche_serializer = DemarcheSerializer(demarche_factory)
demarche_service = DemarcheService(
	DemarcheRepository(
		session,
		demarche_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-demarche')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demarches, meta = demarche_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = demarche_serializer.serialize_many(demarches)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demarches = demarche_service.get_all()
		data = demarche_serializer.serialize_many(demarches)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-demarche')
def store(auth: AuthEntity | None):
	validated = demarche_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demarche = demarche_service.save(validated)
	data = demarche_serializer.serialize(demarche)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-demarche')
def show(auth: AuthEntity | None, id: int): 
	demarche = demarche_service.find_by_id(id)
	data = demarche_serializer.serialize(demarche)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-demarche')
def update(auth: AuthEntity | None, id: int):
	validated = demarche_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demarche = demarche_service.update(
		id=id, validated=validated
	)
	data = demarche_serializer.serialize(demarche)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demarche')
def delete(auth: AuthEntity | None, id: int): 
	demarche = demarche_service.delete(id)
	data = demarche_serializer.serialize(demarche)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED