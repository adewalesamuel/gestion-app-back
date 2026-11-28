from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.compte_bancaire.factory import CompteBancaireFactory
from ...core.rc.compte_bancaire.validator import CompteBancaireValidator
from ...core.rc.compte_bancaire.repository import CompteBancaireRepository
from ...core.rc.compte_bancaire.serializer import CompteBancaireSerializer
from ...core.rc.compte_bancaire.service import CompteBancaireService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/compte-bancaires'
route = Blueprint(
	'compte_bancaire', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

compte_bancaire_validator =  CompteBancaireValidator(session=session)
compte_bancaire_factory = CompteBancaireFactory()
compte_bancaire_serializer = CompteBancaireSerializer(compte_bancaire_factory)
compte_bancaire_service = CompteBancaireService(
	CompteBancaireRepository(
		session,
		compte_bancaire_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-compte_bancaire')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		compte_bancaires, meta = compte_bancaire_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = compte_bancaire_serializer.serialize_many(compte_bancaires)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		compte_bancaires = compte_bancaire_service.get_all()
		data = compte_bancaire_serializer.serialize_many(compte_bancaires)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-compte_bancaire')
def store(auth: AuthEntity | None):
	validated = compte_bancaire_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	compte_bancaire = compte_bancaire_service.save(validated)
	data = compte_bancaire_serializer.serialize(compte_bancaire)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-compte_bancaire')
def show(auth: AuthEntity | None, id: int): 
	compte_bancaire = compte_bancaire_service.find_by_id(id)
	data = compte_bancaire_serializer.serialize(compte_bancaire)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-compte_bancaire')
def update(auth: AuthEntity | None, id: int):
	validated = compte_bancaire_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	compte_bancaire = compte_bancaire_service.update(
		id=id, validated=validated
	)
	data = compte_bancaire_serializer.serialize(compte_bancaire)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-compte_bancaire')
def delete(auth: AuthEntity | None, id: int): 
	compte_bancaire = compte_bancaire_service.delete(id)
	data = compte_bancaire_serializer.serialize(compte_bancaire)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED