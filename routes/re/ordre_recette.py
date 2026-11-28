from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.ordre_recette.factory import OrdreRecetteFactory
from ...core.re.ordre_recette.validator import OrdreRecetteValidator
from ...core.re.ordre_recette.repository import OrdreRecetteRepository
from ...core.re.ordre_recette.serializer import OrdreRecetteSerializer
from ...core.re.ordre_recette.service import OrdreRecetteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/ordre-recettes'
route = Blueprint(
	'ordre_recette', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

ordre_recette_validator =  OrdreRecetteValidator(session=session)
ordre_recette_factory = OrdreRecetteFactory()
ordre_recette_serializer = OrdreRecetteSerializer(ordre_recette_factory)
ordre_recette_service = OrdreRecetteService(
	OrdreRecetteRepository(
		session,
		ordre_recette_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-ordre_recette')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		ordre_recettes, meta = ordre_recette_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = ordre_recette_serializer.serialize_many(ordre_recettes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		ordre_recettes = ordre_recette_service.get_all()
		data = ordre_recette_serializer.serialize_many(ordre_recettes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-ordre_recette')
def store(auth: AuthEntity | None):
	validated = ordre_recette_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	ordre_recette = ordre_recette_service.save(validated)
	data = ordre_recette_serializer.serialize(ordre_recette)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-ordre_recette')
def show(auth: AuthEntity | None, id: int): 
	ordre_recette = ordre_recette_service.find_by_id(id)
	data = ordre_recette_serializer.serialize(ordre_recette)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-ordre_recette')
def update(auth: AuthEntity | None, id: int):
	validated = ordre_recette_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	ordre_recette = ordre_recette_service.update(
		id=id, validated=validated
	)
	data = ordre_recette_serializer.serialize(ordre_recette)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-ordre_recette')
def delete(auth: AuthEntity | None, id: int): 
	ordre_recette = ordre_recette_service.delete(id)
	data = ordre_recette_serializer.serialize(ordre_recette)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED