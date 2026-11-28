from dataclasses import dataclass

@dataclass
class NotificationEntity:
	id: int | None
	ordre_recette_id: int | None
	type_notification: str | None
	message: str | None
	destinataire: str | None
	date_envoi: str | None
	statut_envoi: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None