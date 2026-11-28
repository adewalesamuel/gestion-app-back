from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.partenaire_commercial.factory import PartenaireCommercialFactory
from ...core.rc.partenaire_commercial.validator import PartenaireCommercialValidator
from ...core.rc.partenaire_commercial.repository import PartenaireCommercialRepository
from ...core.rc.partenaire_commercial.serializer import PartenaireCommercialSerializer
from ...core.rc.partenaire_commercial.service import PartenaireCommercialService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/partenaire-commercials'
route = Blueprint(
	'partenaire_commercial', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

partenaire_commercial_validator =  PartenaireCommercialValidator(session=session)
partenaire_commercial_factory = PartenaireCommercialFactory()
partenaire_commercial_serializer = PartenaireCommercialSerializer(partenaire_commercial_factory)
partenaire_commercial_service = PartenaireCommercialService(
	PartenaireCommercialRepository(
		session,
		partenaire_commercial_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-partenaire_commercial')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		partenaire_commercials, meta = partenaire_commercial_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = partenaire_commercial_serializer.serialize_many(partenaire_commercials)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		partenaire_commercials = partenaire_commercial_service.get_all()
		data = partenaire_commercial_serializer.serialize_many(partenaire_commercials)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-partenaire_commercial')
def store(auth: AuthEntity | None):
	validated = partenaire_commercial_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	partenaire_commercial = partenaire_commercial_service.save(validated)
	data = partenaire_commercial_serializer.serialize(partenaire_commercial)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-partenaire_commercial')
def show(auth: AuthEntity | None, id: int): 
	partenaire_commercial = partenaire_commercial_service.find_by_id(id)
	data = partenaire_commercial_serializer.serialize(partenaire_commercial)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-partenaire_commercial')
def update(auth: AuthEntity | None, id: int):
	validated = partenaire_commercial_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	partenaire_commercial = partenaire_commercial_service.update(
		id=id, validated=validated
	)
	data = partenaire_commercial_serializer.serialize(partenaire_commercial)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-partenaire_commercial')
def delete(auth: AuthEntity | None, id: int): 
	partenaire_commercial = partenaire_commercial_service.delete(id)
	data = partenaire_commercial_serializer.serialize(partenaire_commercial)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED