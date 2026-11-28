from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.demandestep.factory import DemandeStepFactory
from ...core.gu.demandestep.validator import DemandeStepValidator
from ...core.gu.demandestep.repository import DemandeStepRepository
from ...core.gu.demandestep.serializer import DemandeStepSerializer
from ...core.gu.demandestep.service import DemandeStepService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/demandesteps'
route = Blueprint(
	'demandestep', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

demandestep_validator =  DemandeStepValidator(session=session)
demandestep_factory = DemandeStepFactory()
demandestep_serializer = DemandeStepSerializer(demandestep_factory)
demandestep_service = DemandeStepService(
	DemandeStepRepository(
		session,
		demandestep_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-demandestep')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		demandesteps, meta = demandestep_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = demandestep_serializer.serialize_many(demandesteps)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		demandesteps = demandestep_service.get_all()
		data = demandestep_serializer.serialize_many(demandesteps)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-demandestep')
def store(auth: AuthEntity | None):
	validated = demandestep_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	demandestep = demandestep_service.save(validated)
	data = demandestep_serializer.serialize(demandestep)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-demandestep')
def show(auth: AuthEntity | None, id: int): 
	demandestep = demandestep_service.find_by_id(id)
	data = demandestep_serializer.serialize(demandestep)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-demandestep')
def update(auth: AuthEntity | None, id: int):
	validated = demandestep_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	demandestep = demandestep_service.update(
		id=id, validated=validated
	)
	data = demandestep_serializer.serialize(demandestep)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-demandestep')
def delete(auth: AuthEntity | None, id: int): 
	demandestep = demandestep_service.delete(id)
	data = demandestep_serializer.serialize(demandestep)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED