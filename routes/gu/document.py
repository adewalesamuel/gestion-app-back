from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.gu.document.factory import DocumentFactory
from ...core.gu.document.validator import DocumentValidator
from ...core.gu.document.repository import DocumentRepository
from ...core.gu.document.serializer import DocumentSerializer
from ...core.gu.document.service import DocumentService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/gu-documents'
route = Blueprint(
	'gu_document', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

document_validator =  DocumentValidator(session=session)
document_factory = DocumentFactory()
document_serializer = DocumentSerializer(document_factory)
document_service = DocumentService(
	DocumentRepository(
		session,
		document_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-document')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		documents, meta = document_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = document_serializer.serialize_many(documents)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		documents = document_service.get_all()
		data = document_serializer.serialize_many(documents)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-document')
def store(auth: AuthEntity | None):
	validated = document_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	document = document_service.save(validated)
	data = document_serializer.serialize(document)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-document')
def show(auth: AuthEntity | None, id: int): 
	document = document_service.find_by_id(id)
	data = document_serializer.serialize(document)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-document')
def update(auth: AuthEntity | None, id: int):
	validated = document_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	document = document_service.update(
		id=id, validated=validated
	)
	data = document_serializer.serialize(document)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-document')
def delete(auth: AuthEntity | None, id: int): 
	document = document_service.delete(id)
	data = document_serializer.serialize(document)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED