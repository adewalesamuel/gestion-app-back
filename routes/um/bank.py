from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.bank.factory import BankFactory
from ...core.um.bank.validator import BankValidator
from ...core.um.bank.repository import BankRepository
from ...core.um.bank.serializer import BankSerializer
from ...core.um.bank.service import BankService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/banks'
route = Blueprint(
	'bank', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

bank_validator =  BankValidator(session=session)
bank_factory = BankFactory()
bank_serializer = BankSerializer(bank_factory)
bank_service = BankService(
	BankRepository(
		session,
		bank_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-bank')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		banks, meta = bank_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = bank_serializer.serialize_many(banks)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		banks = bank_service.get_all()
		data = bank_serializer.serialize_many(banks)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-bank')
def store(auth: AuthEntity | None):
	validated = bank_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	bank = bank_service.save(validated)
	data = bank_serializer.serialize(bank)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-bank')
def show(auth: AuthEntity | None, id: int): 
	bank = bank_service.find_by_id(id)
	data = bank_serializer.serialize(bank)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-bank')
def update(auth: AuthEntity | None, id: int):
	validated = bank_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	bank = bank_service.update(
		id=id, validated=validated
	)
	data = bank_serializer.serialize(bank)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-bank')
def delete(auth: AuthEntity | None, id: int): 
	bank = bank_service.delete(id)
	data = bank_serializer.serialize(bank)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED