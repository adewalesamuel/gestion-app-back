from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.affectation_visite.factory import AffectationVisiteFactory
from ...core.in_.affectation_visite.validator import AffectationVisiteValidator
from ...core.in_.affectation_visite.repository import AffectationVisiteRepository
from ...core.in_.affectation_visite.serializer import AffectationVisiteSerializer
from ...core.in_.affectation_visite.service import AffectationVisiteService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/affectation-visites'
route = Blueprint(
	'affectation_visite', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

affectation_visite_validator =  AffectationVisiteValidator(session=session)
affectation_visite_factory = AffectationVisiteFactory()
affectation_visite_serializer = AffectationVisiteSerializer(affectation_visite_factory)
affectation_visite_service = AffectationVisiteService(
	AffectationVisiteRepository(
		session,
		affectation_visite_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-affectation_visite')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		affectation_visites, meta = affectation_visite_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = affectation_visite_serializer.serialize_many(affectation_visites)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		affectation_visites = affectation_visite_service.get_all()
		data = affectation_visite_serializer.serialize_many(affectation_visites)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-affectation_visite')
def store(auth: AuthEntity | None):
	validated = affectation_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	affectation_visite = affectation_visite_service.save(validated)
	data = affectation_visite_serializer.serialize(affectation_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-affectation_visite')
def show(auth: AuthEntity | None, id: int): 
	affectation_visite = affectation_visite_service.find_by_id(id)
	data = affectation_visite_serializer.serialize(affectation_visite)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-affectation_visite')
def update(auth: AuthEntity | None, id: int):
	validated = affectation_visite_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	affectation_visite = affectation_visite_service.update(
		id=id, validated=validated
	)
	data = affectation_visite_serializer.serialize(affectation_visite)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-affectation_visite')
def delete(auth: AuthEntity | None, id: int): 
	affectation_visite = affectation_visite_service.delete(id)
	data = affectation_visite_serializer.serialize(affectation_visite)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED