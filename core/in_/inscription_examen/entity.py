from dataclasses import dataclass

@dataclass
class InscriptionExamenEntity:
	id: int | None
	examen_id: int | None
	dossier_permis_id: int | None
	resultat: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None