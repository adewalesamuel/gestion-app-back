from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.payment_type_field.factory import PaymentTypeFieldFactory
from ...core.re.payment_type_field.validator import PaymentTypeFieldValidator
from ...core.re.payment_type_field.repository import PaymentTypeFieldRepository
from ...core.re.payment_type_field.serializer import PaymentTypeFieldSerializer
from ...core.re.payment_type_field.service import PaymentTypeFieldService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/payment-type-fields'
route = Blueprint(
	'payment_type_field', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

payment_type_field_validator =  PaymentTypeFieldValidator(session=session)
payment_type_field_factory = PaymentTypeFieldFactory()
payment_type_field_serializer = PaymentTypeFieldSerializer(payment_type_field_factory)
payment_type_field_service = PaymentTypeFieldService(
	PaymentTypeFieldRepository(
		session,
		payment_type_field_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-payment_type_field')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		payment_type_fields, meta = payment_type_field_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = payment_type_field_serializer.serialize_many(payment_type_fields)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		payment_type_fields = payment_type_field_service.get_all()
		data = payment_type_field_serializer.serialize_many(payment_type_fields)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-payment_type_field')
def store(auth: AuthEntity | None):
	validated = payment_type_field_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	payment_type_field = payment_type_field_service.save(validated)
	data = payment_type_field_serializer.serialize(payment_type_field)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-payment_type_field')
def show(auth: AuthEntity | None, id: int): 
	payment_type_field = payment_type_field_service.find_by_id(id)
	data = payment_type_field_serializer.serialize(payment_type_field)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-payment_type_field')
def update(auth: AuthEntity | None, id: int):
	validated = payment_type_field_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	payment_type_field = payment_type_field_service.update(
		id=id, validated=validated
	)
	data = payment_type_field_serializer.serialize(payment_type_field)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-payment_type_field')
def delete(auth: AuthEntity | None, id: int): 
	payment_type_field = payment_type_field_service.delete(id)
	data = payment_type_field_serializer.serialize(payment_type_field)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED