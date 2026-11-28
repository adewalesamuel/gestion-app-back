from dataclasses import dataclass

@dataclass
class CreanceEntity:
	id: int | None
	ordre_recette_id: int | None
	numeroOrdre: str | None
	typeCreance: str | None
	montantInitial: int | None
	montantPaye: int | None
	montantRestant: int | None
	devise: str | None
	dateEcheance: str | None
	statut: str | None
	dateCreation: str | None
	joursDeRetard: int | None
	tauxPaiement: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None