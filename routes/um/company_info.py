from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.company_info.factory import CompanyInfoFactory
from ...core.um.company_info.validator import CompanyInfoValidator
from ...core.um.company_info.repository import CompanyInfoRepository
from ...core.um.company_info.serializer import CompanyInfoSerializer
from ...core.um.company_info.service import CompanyInfoService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/company-infos'
route = Blueprint(
	'company_info', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

company_info_validator =  CompanyInfoValidator(session=session)
company_info_factory = CompanyInfoFactory()
company_info_serializer = CompanyInfoSerializer(company_info_factory)
company_info_service = CompanyInfoService(
	CompanyInfoRepository(
		session,
		company_info_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-company_info')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		company_infos, meta = company_info_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = company_info_serializer.serialize_many(company_infos)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		company_infos = company_info_service.get_all()
		data = company_info_serializer.serialize_many(company_infos)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-company_info')
def store(auth: AuthEntity | None):
	validated = company_info_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	company_info = company_info_service.save(validated)
	data = company_info_serializer.serialize(company_info)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-company_info')
def show(auth: AuthEntity | None, id: int): 
	company_info = company_info_service.find_by_id(id)
	data = company_info_serializer.serialize(company_info)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-company_info')
def update(auth: AuthEntity | None, id: int):
	validated = company_info_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	company_info = company_info_service.update(
		id=id, validated=validated
	)
	data = company_info_serializer.serialize(company_info)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-company_info')
def delete(auth: AuthEntity | None, id: int): 
	company_info = company_info_service.delete(id)
	data = company_info_serializer.serialize(company_info)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED