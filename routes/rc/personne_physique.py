from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.personne_physique.factory import PersonnePhysiqueFactory
from ...core.rc.personne_physique.validator import PersonnePhysiqueValidator
from ...core.rc.personne_physique.repository import PersonnePhysiqueRepository
from ...core.rc.personne_physique.serializer import PersonnePhysiqueSerializer
from ...core.rc.personne_physique.service import PersonnePhysiqueService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/personne-physiques'
route = Blueprint(
	'personne_physique', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

personne_physique_validator =  PersonnePhysiqueValidator(session=session)
personne_physique_factory = PersonnePhysiqueFactory()
personne_physique_serializer = PersonnePhysiqueSerializer(personne_physique_factory)
personne_physique_service = PersonnePhysiqueService(
	PersonnePhysiqueRepository(
		session,
		personne_physique_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-personne_physique')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		personne_physiques, meta = personne_physique_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = personne_physique_serializer.serialize_many(personne_physiques)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		personne_physiques = personne_physique_service.get_all()
		data = personne_physique_serializer.serialize_many(personne_physiques)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-personne_physique')
def store(auth: AuthEntity | None):
	validated = personne_physique_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	personne_physique = personne_physique_service.save(validated)
	data = personne_physique_serializer.serialize(personne_physique)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-personne_physique')
def show(auth: AuthEntity | None, id: int): 
	personne_physique = personne_physique_service.find_by_id(id)
	data = personne_physique_serializer.serialize(personne_physique)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-personne_physique')
def update(auth: AuthEntity | None, id: int):
	validated = personne_physique_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	personne_physique = personne_physique_service.update(
		id=id, validated=validated
	)
	data = personne_physique_serializer.serialize(personne_physique)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-personne_physique')
def delete(auth: AuthEntity | None, id: int): 
	personne_physique = personne_physique_service.delete(id)
	data = personne_physique_serializer.serialize(personne_physique)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED