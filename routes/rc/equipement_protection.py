from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.equipement_protection.factory import EquipementProtectionFactory
from ...core.rc.equipement_protection.validator import EquipementProtectionValidator
from ...core.rc.equipement_protection.repository import EquipementProtectionRepository
from ...core.rc.equipement_protection.serializer import EquipementProtectionSerializer
from ...core.rc.equipement_protection.service import EquipementProtectionService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/equipement-protections'
route = Blueprint(
	'equipement_protection', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

equipement_protection_validator =  EquipementProtectionValidator(session=session)
equipement_protection_factory = EquipementProtectionFactory()
equipement_protection_serializer = EquipementProtectionSerializer(equipement_protection_factory)
equipement_protection_service = EquipementProtectionService(
	EquipementProtectionRepository(
		session,
		equipement_protection_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-equipement_protection')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		equipement_protections, meta = equipement_protection_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = equipement_protection_serializer.serialize_many(equipement_protections)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		equipement_protections = equipement_protection_service.get_all()
		data = equipement_protection_serializer.serialize_many(equipement_protections)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-equipement_protection')
def store(auth: AuthEntity | None):
	validated = equipement_protection_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	equipement_protection = equipement_protection_service.save(validated)
	data = equipement_protection_serializer.serialize(equipement_protection)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-equipement_protection')
def show(auth: AuthEntity | None, id: int): 
	equipement_protection = equipement_protection_service.find_by_id(id)
	data = equipement_protection_serializer.serialize(equipement_protection)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-equipement_protection')
def update(auth: AuthEntity | None, id: int):
	validated = equipement_protection_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	equipement_protection = equipement_protection_service.update(
		id=id, validated=validated
	)
	data = equipement_protection_serializer.serialize(equipement_protection)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-equipement_protection')
def delete(auth: AuthEntity | None, id: int): 
	equipement_protection = equipement_protection_service.delete(id)
	data = equipement_protection_serializer.serialize(equipement_protection)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED