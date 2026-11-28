from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.adresse.factory import AdresseFactory
from ...core.rc.adresse.validator import AdresseValidator
from ...core.rc.adresse.repository import AdresseRepository
from ...core.rc.adresse.serializer import AdresseSerializer
from ...core.rc.adresse.service import AdresseService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/adresses'
route = Blueprint(
	'adresse', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

adresse_validator =  AdresseValidator(session=session)
adresse_factory = AdresseFactory()
adresse_serializer = AdresseSerializer(adresse_factory)
adresse_service = AdresseService(
	AdresseRepository(
		session,
		adresse_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-adresse')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		adresses, meta = adresse_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = adresse_serializer.serialize_many(adresses)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		adresses = adresse_service.get_all()
		data = adresse_serializer.serialize_many(adresses)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-adresse')
def store(auth: AuthEntity | None):
	validated = adresse_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	adresse = adresse_service.save(validated)
	data = adresse_serializer.serialize(adresse)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-adresse')
def show(auth: AuthEntity | None, id: int): 
	adresse = adresse_service.find_by_id(id)
	data = adresse_serializer.serialize(adresse)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-adresse')
def update(auth: AuthEntity | None, id: int):
	validated = adresse_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	adresse = adresse_service.update(
		id=id, validated=validated
	)
	data = adresse_serializer.serialize(adresse)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-adresse')
def delete(auth: AuthEntity | None, id: int): 
	adresse = adresse_service.delete(id)
	data = adresse_serializer.serialize(adresse)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED