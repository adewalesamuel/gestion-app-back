from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.piece_jointe.factory import PieceJointeFactory
from ...core.re.piece_jointe.validator import PieceJointeValidator
from ...core.re.piece_jointe.repository import PieceJointeRepository
from ...core.re.piece_jointe.serializer import PieceJointeSerializer
from ...core.re.piece_jointe.service import PieceJointeService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/piece-jointes'
route = Blueprint(
	'piece_jointe', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

piece_jointe_validator =  PieceJointeValidator(session=session)
piece_jointe_factory = PieceJointeFactory()
piece_jointe_serializer = PieceJointeSerializer(piece_jointe_factory)
piece_jointe_service = PieceJointeService(
	PieceJointeRepository(
		session,
		piece_jointe_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-piece_jointe')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		piece_jointes, meta = piece_jointe_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = piece_jointe_serializer.serialize_many(piece_jointes)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		piece_jointes = piece_jointe_service.get_all()
		data = piece_jointe_serializer.serialize_many(piece_jointes)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-piece_jointe')
def store(auth: AuthEntity | None):
	validated = piece_jointe_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	piece_jointe = piece_jointe_service.save(validated)
	data = piece_jointe_serializer.serialize(piece_jointe)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-piece_jointe')
def show(auth: AuthEntity | None, id: int): 
	piece_jointe = piece_jointe_service.find_by_id(id)
	data = piece_jointe_serializer.serialize(piece_jointe)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-piece_jointe')
def update(auth: AuthEntity | None, id: int):
	validated = piece_jointe_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	piece_jointe = piece_jointe_service.update(
		id=id, validated=validated
	)
	data = piece_jointe_serializer.serialize(piece_jointe)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-piece_jointe')
def delete(auth: AuthEntity | None, id: int): 
	piece_jointe = piece_jointe_service.delete(id)
	data = piece_jointe_serializer.serialize(piece_jointe)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED