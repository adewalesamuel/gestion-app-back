from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.contact.factory import ContactFactory
from ...core.um.contact.validator import ContactValidator
from ...core.um.contact.repository import ContactRepository
from ...core.um.contact.serializer import ContactSerializer
from ...core.um.contact.service import ContactService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/um-contacts'
route = Blueprint(
	'um_contact', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

contact_validator =  ContactValidator(session=session)
contact_factory = ContactFactory()
contact_serializer = ContactSerializer(contact_factory)
contact_service = ContactService(
	ContactRepository(
		session,
		contact_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-contact')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		contacts, meta = contact_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = contact_serializer.serialize_many(contacts)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		contacts = contact_service.get_all()
		data = contact_serializer.serialize_many(contacts)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-contact')
def store(auth: AuthEntity | None):
	validated = contact_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	contact = contact_service.save(validated)
	data = contact_serializer.serialize(contact)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-contact')
def show(auth: AuthEntity | None, id: int): 
	contact = contact_service.find_by_id(id)
	data = contact_serializer.serialize(contact)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-contact')
def update(auth: AuthEntity | None, id: int):
	validated = contact_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	contact = contact_service.update(
		id=id, validated=validated
	)
	data = contact_serializer.serialize(contact)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-contact')
def delete(auth: AuthEntity | None, id: int): 
	contact = contact_service.delete(id)
	data = contact_serializer.serialize(contact)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED