from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.family.factory import FamilyFactory
from ...core.gu.family.validator import FamilyValidator
from ...core.gu.family.repository import FamilyRepository
from ...core.gu.family.serializer import FamilySerializer
from ...core.gu.family.service import FamilyService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/familys'
route = Blueprint(
	'family', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

family_validator =  FamilyValidator(session=session)
family_factory = FamilyFactory()
family_serializer = FamilySerializer(family_factory)
family_service = FamilyService(
	FamilyRepository(
		session,
		family_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-family')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		familys, meta = family_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = family_serializer.serialize_many(familys)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		familys = family_service.get_all()
		data = family_serializer.serialize_many(familys)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-family')
def store(auth: AuthEntity | None):
	validated = family_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	family = family_service.save(validated)
	data = family_serializer.serialize(family)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-family')
def show(auth: AuthEntity | None, id: int): 
	family = family_service.find_by_id(id)
	data = family_serializer.serialize(family)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-family')
def update(auth: AuthEntity | None, id: int):
	validated = family_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	family = family_service.update(
		id=id, validated=validated
	)
	data = family_serializer.serialize(family)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-family')
def delete(auth: AuthEntity | None, id: int): 
	family = family_service.delete(id)
	data = family_serializer.serialize(family)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED