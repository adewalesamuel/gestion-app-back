from dataclasses import dataclass

@dataclass
class ReglementEntity:
	id: int | None
	ordre_recette_id: int | None
	montant: int | None
	devise: str | None
	modeReglement: str | None
	lieuPaiement: str | None
	reference: str | None
	datePaiement: str | None
	dateEnregistrement: str | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None