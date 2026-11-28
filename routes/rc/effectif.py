from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.effectif.factory import EffectifFactory
from ...core.rc.effectif.validator import EffectifValidator
from ...core.rc.effectif.repository import EffectifRepository
from ...core.rc.effectif.serializer import EffectifSerializer
from ...core.rc.effectif.service import EffectifService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/effectifs'
route = Blueprint(
	'effectif', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

effectif_validator =  EffectifValidator(session=session)
effectif_factory = EffectifFactory()
effectif_serializer = EffectifSerializer(effectif_factory)
effectif_service = EffectifService(
	EffectifRepository(
		session,
		effectif_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-effectif')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		effectifs, meta = effectif_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = effectif_serializer.serialize_many(effectifs)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		effectifs = effectif_service.get_all()
		data = effectif_serializer.serialize_many(effectifs)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-effectif')
def store(auth: AuthEntity | None):
	validated = effectif_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	effectif = effectif_service.save(validated)
	data = effectif_serializer.serialize(effectif)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-effectif')
def show(auth: AuthEntity | None, id: int): 
	effectif = effectif_service.find_by_id(id)
	data = effectif_serializer.serialize(effectif)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-effectif')
def update(auth: AuthEntity | None, id: int):
	validated = effectif_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	effectif = effectif_service.update(
		id=id, validated=validated
	)
	data = effectif_serializer.serialize(effectif)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-effectif')
def delete(auth: AuthEntity | None, id: int): 
	effectif = effectif_service.delete(id)
	data = effectif_serializer.serialize(effectif)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED