from http import HTTPStatus
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import Unauthorized

from ... import config
from ...db import session
from ...constants import MAX_PAGE_SIZE
from ...utils.decorators import user_required#, can, admin_required 
from ...core.um.profile.factory import ProfileFactory
from ...core.um.profile.validator import ProfileValidator
from ...core.um.profile.repository import ProfileRepository
from ...core.um.profile.serializer import ProfileSerializer
from ...core.um.profile.service import ProfileService
from ...core.auth.entity import AuthEntity

ENDPOINT = '/um-profiles'
route = Blueprint(
	'um_profile', 
	__name__, 
	url_prefix = config.app.get('API_PREFIX')
)

profile_validator =  ProfileValidator(session=session)
profile_factory = ProfileFactory()
profile_serializer = ProfileSerializer(profile_factory)
profile_service = ProfileService(
	ProfileRepository(
		session,
		profile_factory,
	)
)

@route.get(f'{ENDPOINT}')
@user_required
# @can('index-profile')
def index(auth: AuthEntity | None):
	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		profiles, meta = profile_service.get_paginated(
			page=page, page_size=MAX_PAGE_SIZE
		)
		data = profile_serializer.serialize_many(profiles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		profiles = profile_service.get_all()
		data = profile_serializer.serialize_many(profiles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.get(f'/user{ENDPOINT}')
@user_required
# @can('index-profile')
def index_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	response = {'success': True}
	page = request.args.get('page', type=int)

	if (page is not None):
		profiles, meta = profile_service.get_paginated_by_user_id(
			user_id=auth.id, page=page, page_size=MAX_PAGE_SIZE
		)
		data = profile_serializer.serialize_many(profiles)
		response = {
			**response, 
			**meta,
			'data': data
		}
	else:
		profiles = profile_service.get_all_by_user_id(auth.id)
		data = profile_serializer.serialize_many(profiles)
		response = {
			**response, 
			'data': data
		}

	return jsonify(response), HTTPStatus.OK


@route.post(f'{ENDPOINT}')
@user_required
# @can('store-profile')
def store(auth: AuthEntity | None):
	validated = profile_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	profile = profile_service.save(validated)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED
	
	
@route.post(f'/user{ENDPOINT}')
@user_required
# @can('store-profile')
def store_by_user(auth: AuthEntity):
	if auth.id is None: raise Unauthorized

	validated = profile_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=False
	)
	profile = profile_service.save_by_user_id(
		validated, user_id=auth.id
	)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.CREATED


@route.get(f'{ENDPOINT}/<int:id>')
@user_required
# @can('show-profile')
def show(auth: AuthEntity | None, id: int): 
	profile = profile_service.find_by_id(id)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK
	
	
@route.get(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('show-profile')
def show_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized

	profile = profile_service.find_by_user_id(
		id=id, user_id=auth.id
	)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}
	
	return jsonify(response), HTTPStatus.OK


@route.put(f'{ENDPOINT}/<int:id>')
@user_required
# @can('update-profile')
def update(auth: AuthEntity | None, id: int):
	validated = profile_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	profile = profile_service.update(
		id=id, validated=validated
	)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.put(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('update-profile')
def update_by_user(auth: AuthEntity, id: int):
	if auth.id is None: raise Unauthorized

	validated = profile_validator.validate(
		data=request.get_json(silent=True) or dict(), 
		partial=True
	)
	profile = profile_service.update_by_user_id(
		id=id, validated=validated, user_id=auth.id
	)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}
	return jsonify(response), HTTPStatus.ACCEPTED


@route.delete(f'{ENDPOINT}/<int:id>')
@user_required
# @can('delete-profile')
def delete(auth: AuthEntity | None, id: int): 
	profile = profile_service.delete(id)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED
	
	
@route.delete(f'/user{ENDPOINT}/<int:id>')
@user_required
# @can('delete-profile')
def delete_by_user(auth: AuthEntity, id: int): 
	if auth.id is None: raise Unauthorized 

	profile = profile_service.delete_by_user_id(
		id=id, user_id=auth.id
	)
	data = profile_serializer.serialize(profile)
	response = {
		'success': True,
		'data': data
	}

	return jsonify(response), HTTPStatus.ACCEPTED