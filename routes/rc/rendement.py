from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.rendement.factory import RendementFactory
from ...core.rc.rendement.validator import RendementValidator
from ...core.rc.rendement.repository import RendementRepository
from ...core.rc.rendement.serializer import RendementSerializer
from ...core.rc.rendement.service import RendementService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/rendements'
route = Blueprint(
	'rendement', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

rendement_validator =  RendementValidator(session=session)
rendement_factory = RendementFactory()
rendement_serializer = RendementSerializer(rendement_factory)
rendement_service = RendementService(
	RendementRepository(
		session,
		rendement_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-rendement')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		rendements, meta = rendement_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = rendement_serializer.serialize_many(rendements)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		rendements = rendement_service.get_all()
		data = rendement_serializer.serialize_many(rendements)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-rendement')
def store(auth: AuthEntity | None):
	validated = rendement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	rendement = rendement_service.save(validated)
	data = rendement_serializer.serialize(rendement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-rendement')
def show(auth: AuthEntity | None, id: int): 
	rendement = rendement_service.find_by_id(id)
	data = rendement_serializer.serialize(rendement)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-rendement')
def update(auth: AuthEntity | None, id: int):
	validated = rendement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	rendement = rendement_service.update(
		id=id, validated=validated
	)
	data = rendement_serializer.serialize(rendement)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-rendement')
def delete(auth: AuthEntity | None, id: int): 
	rendement = rendement_service.delete(id)
	data = rendement_serializer.serialize(rendement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED