from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.suivi_workflow import SuiviWorkflow
from .abstraction import ISuiviWorkflowFactory, ISuiviWorkflowRepository
from .entity import SuiviWorkflowEntity

class SuiviWorkflowRepository(ISuiviWorkflowRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ISuiviWorkflowFactory
	):
		self.model = SuiviWorkflow
		self.session = session
		self.factory = factory

	def get_all(self) -> List[SuiviWorkflowEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		suivi_workflows = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(suivi_workflows)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SuiviWorkflowEntity], dict[str, Any]]:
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
		suivi_workflows =  suivi_workflows = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		suivi_workflow_list = list(suivi_workflows)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(suivi_workflow_list[:]),
			'total': total,
		}

		return (
			suivi_workflow_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> SuiviWorkflowEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		suivi_workflow = self.factory.model_to_entity(model)
		return suivi_workflow
	
	def save(self, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflowEntity:
		model = self.model()
		
		model.ordre_recette_id = suivi_workflow.ordre_recette_id or model.ordre_recette_id
		model.etape_actuelle = suivi_workflow.etape_actuelle or model.etape_actuelle
		model.responsable_actuelle = suivi_workflow.responsable_actuelle or model.responsable_actuelle
		model.date_etape = suivi_workflow.date_etape or model.date_etape
		model.statut = suivi_workflow.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		suivi_workflow = self.factory.model_to_entity(model)

		return suivi_workflow

	def update(self, id: int, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflowEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return suivi_workflow
		
		model.ordre_recette_id = suivi_workflow.ordre_recette_id or model.ordre_recette_id
		model.etape_actuelle = suivi_workflow.etape_actuelle or model.etape_actuelle
		model.responsable_actuelle = suivi_workflow.responsable_actuelle or model.responsable_actuelle
		model.date_etape = suivi_workflow.date_etape or model.date_etape
		model.statut = suivi_workflow.statut or model.statut
		
		self.session.commit()

		suivi_workflow = self.factory.model_to_entity(model)

		return suivi_workflow

	def delete(self, id: int) -> SuiviWorkflowEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		suivi_workflow = self.factory.model_to_entity(model)

		if model is None: return suivi_workflow

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return suivi_workflow