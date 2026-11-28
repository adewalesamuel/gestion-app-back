from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.re.payment.factory import PaymentFactory
from ...core.re.payment.validator import PaymentValidator
from ...core.re.payment.repository import PaymentRepository
from ...core.re.payment.serializer import PaymentSerializer
from ...core.re.payment.service import PaymentService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/payments'
route = Blueprint(
	'payment', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

payment_validator =  PaymentValidator(session=session)
payment_factory = PaymentFactory()
payment_serializer = PaymentSerializer(payment_factory)
payment_service = PaymentService(
	PaymentRepository(
		session,
		payment_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-payment')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		payments, meta = payment_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = payment_serializer.serialize_many(payments)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		payments = payment_service.get_all()
		data = payment_serializer.serialize_many(payments)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-payment')
def store(auth: AuthEntity | None):
	validated = payment_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	payment = payment_service.save(validated)
	data = payment_serializer.serialize(payment)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-payment')
def show(auth: AuthEntity | None, id: int): 
	payment = payment_service.find_by_id(id)
	data = payment_serializer.serialize(payment)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-payment')
def update(auth: AuthEntity | None, id: int):
	validated = payment_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	payment = payment_service.update(
		id=id, validated=validated
	)
	data = payment_serializer.serialize(payment)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-payment')
def delete(auth: AuthEntity | None, id: int): 
	payment = payment_service.delete(id)
	data = payment_serializer.serialize(payment)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED