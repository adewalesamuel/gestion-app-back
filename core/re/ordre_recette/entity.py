from dataclasses import dataclass

@dataclass
class OrdreRecetteEntity:
	id: int | None
	nomContribuable: str | None
	typeContribuable: str | None
	emailContribuable: str | None
	telephoneContribuable: str | None
	natureRecette: str | None
	montantTotal: int | None
	montantPaye: int | None
	montantRestant: int | None
	devise: str | None
	dateEcheance: str | None
	statut: str | None
	dateCreation: str | None
	dateValidation: str | None
	source: str | None
	referenceDemandeSource: str | None
	creeParUtilisateur: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None