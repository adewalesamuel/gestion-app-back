from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.dossier_permis.factory import DossierPermisFactory
from ...core.in_.dossier_permis.validator import DossierPermisValidator
from ...core.in_.dossier_permis.repository import DossierPermisRepository
from ...core.in_.dossier_permis.serializer import DossierPermisSerializer
from ...core.in_.dossier_permis.service import DossierPermisService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/dossier-permiss'
route = Blueprint(
	'dossier_permis', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

dossier_permis_validator =  DossierPermisValidator(session=session)
dossier_permis_factory = DossierPermisFactory()
dossier_permis_serializer = DossierPermisSerializer(dossier_permis_factory)
dossier_permis_service = DossierPermisService(
	DossierPermisRepository(
		session,
		dossier_permis_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-dossier_permis')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		dossier_permiss, meta = dossier_permis_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = dossier_permis_serializer.serialize_many(dossier_permiss)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		dossier_permiss = dossier_permis_service.get_all()
		data = dossier_permis_serializer.serialize_many(dossier_permiss)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-dossier_permis')
def store(auth: AuthEntity | None):
	validated = dossier_permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	dossier_permis = dossier_permis_service.save(validated)
	data = dossier_permis_serializer.serialize(dossier_permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-dossier_permis')
def show(auth: AuthEntity | None, id: int): 
	dossier_permis = dossier_permis_service.find_by_id(id)
	data = dossier_permis_serializer.serialize(dossier_permis)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-dossier_permis')
def update(auth: AuthEntity | None, id: int):
	validated = dossier_permis_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	dossier_permis = dossier_permis_service.update(
		id=id, validated=validated
	)
	data = dossier_permis_serializer.serialize(dossier_permis)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-dossier_permis')
def delete(auth: AuthEntity | None, id: int): 
	dossier_permis = dossier_permis_service.delete(id)
	data = dossier_permis_serializer.serialize(dossier_permis)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED