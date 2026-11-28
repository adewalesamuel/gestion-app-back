from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.contact import UM_Contact
from .abstraction import IContactFactory, IContactRepository
from .entity import ContactEntity

class ContactRepository(IContactRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IContactFactory
	):
		self.model = UM_Contact
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ContactEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		contacts = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(contacts)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ContactEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		contacts =  contacts = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		contact_list = list(contacts)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(contact_list[:]),
			'total': total,
		}

		return (
			contact_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ContactEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		contact = self.factory.model_to_entity(model)
		return contact
	
	def save(self, contact: ContactEntity) -> ContactEntity:
		model = self.model()
		
		model.profile_id = contact.profile_id or model.profile_id
		model.company_info_id = contact.company_info_id or model.company_info_id
		model.type = contact.type or model.type
		model.valeur = contact.valeur or model.valeur
		
		self.session.add(model)
		self.session.commit()

		contact = self.factory.model_to_entity(model)

		return contact

	def update(self, id: int, contact: ContactEntity) -> ContactEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return contact
		
		model.profile_id = contact.profile_id or model.profile_id
		model.company_info_id = contact.company_info_id or model.company_info_id
		model.type = contact.type or model.type
		model.valeur = contact.valeur or model.valeur
		
		self.session.commit()

		contact = self.factory.model_to_entity(model)

		return contact

	def delete(self, id: int) -> ContactEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		contact = self.factory.model_to_entity(model)

		if model is None: return contact

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return contact