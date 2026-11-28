from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.investissement.factory import InvestissementFactory
from ...core.rc.investissement.validator import InvestissementValidator
from ...core.rc.investissement.repository import InvestissementRepository
from ...core.rc.investissement.serializer import InvestissementSerializer
from ...core.rc.investissement.service import InvestissementService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/investissements'
route = Blueprint(
	'investissement', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

investissement_validator =  InvestissementValidator(session=session)
investissement_factory = InvestissementFactory()
investissement_serializer = InvestissementSerializer(investissement_factory)
investissement_service = InvestissementService(
	InvestissementRepository(
		session,
		investissement_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-investissement')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		investissements, meta = investissement_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = investissement_serializer.serialize_many(investissements)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		investissements = investissement_service.get_all()
		data = investissement_serializer.serialize_many(investissements)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-investissement')
def store(auth: AuthEntity | None):
	validated = investissement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	investissement = investissement_service.save(validated)
	data = investissement_serializer.serialize(investissement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-investissement')
def show(auth: AuthEntity | None, id: int): 
	investissement = investissement_service.find_by_id(id)
	data = investissement_serializer.serialize(investissement)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-investissement')
def update(auth: AuthEntity | None, id: int):
	validated = investissement_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	investissement = investissement_service.update(
		id=id, validated=validated
	)
	data = investissement_serializer.serialize(investissement)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-investissement')
def delete(auth: AuthEntity | None, id: int): 
	investissement = investissement_service.delete(id)
	data = investissement_serializer.serialize(investissement)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED