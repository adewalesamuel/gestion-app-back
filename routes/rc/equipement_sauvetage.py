from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.equipement_sauvetage.factory import EquipementSauvetageFactory
from ...core.rc.equipement_sauvetage.validator import EquipementSauvetageValidator
from ...core.rc.equipement_sauvetage.repository import EquipementSauvetageRepository
from ...core.rc.equipement_sauvetage.serializer import EquipementSauvetageSerializer
from ...core.rc.equipement_sauvetage.service import EquipementSauvetageService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/equipement-sauvetages'
route = Blueprint(
	'equipement_sauvetage', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

equipement_sauvetage_validator =  EquipementSauvetageValidator(session=session)
equipement_sauvetage_factory = EquipementSauvetageFactory()
equipement_sauvetage_serializer = EquipementSauvetageSerializer(equipement_sauvetage_factory)
equipement_sauvetage_service = EquipementSauvetageService(
	EquipementSauvetageRepository(
		session,
		equipement_sauvetage_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-equipement_sauvetage')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		equipement_sauvetages, meta = equipement_sauvetage_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = equipement_sauvetage_serializer.serialize_many(equipement_sauvetages)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		equipement_sauvetages = equipement_sauvetage_service.get_all()
		data = equipement_sauvetage_serializer.serialize_many(equipement_sauvetages)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-equipement_sauvetage')
def store(auth: AuthEntity | None):
	validated = equipement_sauvetage_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	equipement_sauvetage = equipement_sauvetage_service.save(validated)
	data = equipement_sauvetage_serializer.serialize(equipement_sauvetage)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-equipement_sauvetage')
def show(auth: AuthEntity | None, id: int): 
	equipement_sauvetage = equipement_sauvetage_service.find_by_id(id)
	data = equipement_sauvetage_serializer.serialize(equipement_sauvetage)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-equipement_sauvetage')
def update(auth: AuthEntity | None, id: int):
	validated = equipement_sauvetage_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	equipement_sauvetage = equipement_sauvetage_service.update(
		id=id, validated=validated
	)
	data = equipement_sauvetage_serializer.serialize(equipement_sauvetage)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-equipement_sauvetage')
def delete(auth: AuthEntity | None, id: int): 
	equipement_sauvetage = equipement_sauvetage_service.delete(id)
	data = equipement_sauvetage_serializer.serialize(equipement_sauvetage)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED