from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.affectation_controle.factory import AffectationControleFactory
from ...core.in_.affectation_controle.validator import AffectationControleValidator
from ...core.in_.affectation_controle.repository import AffectationControleRepository
from ...core.in_.affectation_controle.serializer import AffectationControleSerializer
from ...core.in_.affectation_controle.service import AffectationControleService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/affectation-controles'
route = Blueprint(
	'affectation_controle', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

affectation_controle_validator =  AffectationControleValidator(session=session)
affectation_controle_factory = AffectationControleFactory()
affectation_controle_serializer = AffectationControleSerializer(affectation_controle_factory)
affectation_controle_service = AffectationControleService(
	AffectationControleRepository(
		session,
		affectation_controle_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-affectation_controle')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		affectation_controles, meta = affectation_controle_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = affectation_controle_serializer.serialize_many(affectation_controles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		affectation_controles = affectation_controle_service.get_all()
		data = affectation_controle_serializer.serialize_many(affectation_controles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-affectation_controle')
def store(auth: AuthEntity | None):
	validated = affectation_controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	affectation_controle = affectation_controle_service.save(validated)
	data = affectation_controle_serializer.serialize(affectation_controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-affectation_controle')
def show(auth: AuthEntity | None, id: int): 
	affectation_controle = affectation_controle_service.find_by_id(id)
	data = affectation_controle_serializer.serialize(affectation_controle)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-affectation_controle')
def update(auth: AuthEntity | None, id: int):
	validated = affectation_controle_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	affectation_controle = affectation_controle_service.update(
		id=id, validated=validated
	)
	data = affectation_controle_serializer.serialize(affectation_controle)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-affectation_controle')
def delete(auth: AuthEntity | None, id: int): 
	affectation_controle = affectation_controle_service.delete(id)
	data = affectation_controle_serializer.serialize(affectation_controle)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED