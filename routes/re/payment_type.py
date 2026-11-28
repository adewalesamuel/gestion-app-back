from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.payment_type.factory import PaymentTypeFactory
from ...core.re.payment_type.validator import PaymentTypeValidator
from ...core.re.payment_type.repository import PaymentTypeRepository
from ...core.re.payment_type.serializer import PaymentTypeSerializer
from ...core.re.payment_type.service import PaymentTypeService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/payment-types'
route = Blueprint(
	'payment_type', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

payment_type_validator =  PaymentTypeValidator(session=session)
payment_type_factory = PaymentTypeFactory()
payment_type_serializer = PaymentTypeSerializer(payment_type_factory)
payment_type_service = PaymentTypeService(
	PaymentTypeRepository(
		session,
		payment_type_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-payment_type')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		payment_types, meta = payment_type_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = payment_type_serializer.serialize_many(payment_types)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		payment_types = payment_type_service.get_all()
		data = payment_type_serializer.serialize_many(payment_types)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-payment_type')
def store(auth: AuthEntity | None):
	validated = payment_type_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	payment_type = payment_type_service.save(validated)
	data = payment_type_serializer.serialize(payment_type)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-payment_type')
def show(auth: AuthEntity | None, id: int): 
	payment_type = payment_type_service.find_by_id(id)
	data = payment_type_serializer.serialize(payment_type)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-payment_type')
def update(auth: AuthEntity | None, id: int):
	validated = payment_type_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	payment_type = payment_type_service.update(
		id=id, validated=validated
	)
	data = payment_type_serializer.serialize(payment_type)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-payment_type')
def delete(auth: AuthEntity | None, id: int): 
	payment_type = payment_type_service.delete(id)
	data = payment_type_serializer.serialize(payment_type)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED