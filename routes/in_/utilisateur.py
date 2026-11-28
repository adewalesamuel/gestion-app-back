from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.in_.utilisateur.factory import UtilisateurFactory
from ...core.in_.utilisateur.validator import UtilisateurValidator
from ...core.in_.utilisateur.repository import UtilisateurRepository
from ...core.in_.utilisateur.serializer import UtilisateurSerializer
from ...core.in_.utilisateur.service import UtilisateurService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/utilisateurs'
route = Blueprint(
	'utilisateur', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

utilisateur_validator =  UtilisateurValidator(session=session)
utilisateur_factory = UtilisateurFactory()
utilisateur_serializer = UtilisateurSerializer(utilisateur_factory)
utilisateur_service = UtilisateurService(
	UtilisateurRepository(
		session,
		utilisateur_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-utilisateur')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		utilisateurs, meta = utilisateur_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = utilisateur_serializer.serialize_many(utilisateurs)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		utilisateurs = utilisateur_service.get_all()
		data = utilisateur_serializer.serialize_many(utilisateurs)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-utilisateur')
def store(auth: AuthEntity | None):
	validated = utilisateur_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	utilisateur = utilisateur_service.save(validated)
	data = utilisateur_serializer.serialize(utilisateur)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-utilisateur')
def show(auth: AuthEntity | None, id: int): 
	utilisateur = utilisateur_service.find_by_id(id)
	data = utilisateur_serializer.serialize(utilisateur)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-utilisateur')
def update(auth: AuthEntity | None, id: int):
	validated = utilisateur_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	utilisateur = utilisateur_service.update(
		id=id, validated=validated
	)
	data = utilisateur_serializer.serialize(utilisateur)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-utilisateur')
def delete(auth: AuthEntity | None, id: int): 
	utilisateur = utilisateur_service.delete(id)
	data = utilisateur_serializer.serialize(utilisateur)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED