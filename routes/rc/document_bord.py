from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.document_bord.factory import DocumentBordFactory
from ...core.rc.document_bord.validator import DocumentBordValidator
from ...core.rc.document_bord.repository import DocumentBordRepository
from ...core.rc.document_bord.serializer import DocumentBordSerializer
from ...core.rc.document_bord.service import DocumentBordService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/document-bords'
route = Blueprint(
	'document_bord', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

document_bord_validator =  DocumentBordValidator(session=session)
document_bord_factory = DocumentBordFactory()
document_bord_serializer = DocumentBordSerializer(document_bord_factory)
document_bord_service = DocumentBordService(
	DocumentBordRepository(
		session,
		document_bord_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-document_bord')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		document_bords, meta = document_bord_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = document_bord_serializer.serialize_many(document_bords)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		document_bords = document_bord_service.get_all()
		data = document_bord_serializer.serialize_many(document_bords)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-document_bord')
def store(auth: AuthEntity | None):
	validated = document_bord_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	document_bord = document_bord_service.save(validated)
	data = document_bord_serializer.serialize(document_bord)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-document_bord')
def show(auth: AuthEntity | None, id: int): 
	document_bord = document_bord_service.find_by_id(id)
	data = document_bord_serializer.serialize(document_bord)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-document_bord')
def update(auth: AuthEntity | None, id: int):
	validated = document_bord_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	document_bord = document_bord_service.update(
		id=id, validated=validated
	)
	data = document_bord_serializer.serialize(document_bord)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-document_bord')
def delete(auth: AuthEntity | None, id: int): 
	document_bord = document_bord_service.delete(id)
	data = document_bord_serializer.serialize(document_bord)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED