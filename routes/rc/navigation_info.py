from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.rc.navigation_info.factory import NavigationInfoFactory
from ...core.rc.navigation_info.validator import NavigationInfoValidator
from ...core.rc.navigation_info.repository import NavigationInfoRepository
from ...core.rc.navigation_info.serializer import NavigationInfoSerializer
from ...core.rc.navigation_info.service import NavigationInfoService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/navigation-infos'
route = Blueprint(
	'navigation_info', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

navigation_info_validator =  NavigationInfoValidator(session=session)
navigation_info_factory = NavigationInfoFactory()
navigation_info_serializer = NavigationInfoSerializer(navigation_info_factory)
navigation_info_service = NavigationInfoService(
	NavigationInfoRepository(
		session,
		navigation_info_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-navigation_info')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		navigation_infos, meta = navigation_info_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = navigation_info_serializer.serialize_many(navigation_infos)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		navigation_infos = navigation_info_service.get_all()
		data = navigation_info_serializer.serialize_many(navigation_infos)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-navigation_info')
def store(auth: AuthEntity | None):
	validated = navigation_info_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	navigation_info = navigation_info_service.save(validated)
	data = navigation_info_serializer.serialize(navigation_info)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-navigation_info')
def show(auth: AuthEntity | None, id: int): 
	navigation_info = navigation_info_service.find_by_id(id)
	data = navigation_info_serializer.serialize(navigation_info)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-navigation_info')
def update(auth: AuthEntity | None, id: int):
	validated = navigation_info_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	navigation_info = navigation_info_service.update(
		id=id, validated=validated
	)
	data = navigation_info_serializer.serialize(navigation_info)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-navigation_info')
def delete(auth: AuthEntity | None, id: int): 
	navigation_info = navigation_info_service.delete(id)
	data = navigation_info_serializer.serialize(navigation_info)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED