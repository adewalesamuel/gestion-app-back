from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.reglement.factory import ReglementFactory
from ...core.re.reglement.validator import ReglementValidator
from ...core.re.reglement.repository import ReglementRepository
from ...core.re.reglement.serializer import ReglementSerializer
from ...core.re.reglement.service import ReglementService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/reglements'
route = Blueprint(
	'reglement', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

reglement_validator =  ReglementValidator(session=session)
reglement_factory = ReglementFactory()
reglement_serializer = ReglementSerializer(reglement_factory)
reglement_service = ReglementService(
	ReglementRepository(
		session,
		reglement_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-reglement')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		reglements, meta = reglement_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = reglement_serializer.serialize_many(reglements)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		reglements = reglement_service.get_all()
		data = reglement_serializer.serialize_many(reglements)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-reglement')
def store(auth: AuthEntity | None):
	validated = reglement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	reglement = reglement_service.save(validated)
	data = reglement_serializer.serialize(reglement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-reglement')
def show(auth: AuthEntity | None, id: int): 
	reglement = reglement_service.find_by_id(id)
	data = reglement_serializer.serialize(reglement)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-reglement')
def update(auth: AuthEntity | None, id: int):
	validated = reglement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	reglement = reglement_service.update(
		id=id, validated=validated
	)
	data = reglement_serializer.serialize(reglement)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-reglement')
def delete(auth: AuthEntity | None, id: int): 
	reglement = reglement_service.delete(id)
	data = reglement_serializer.serialize(reglement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED