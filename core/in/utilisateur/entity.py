from dataclasses import dataclass

@dataclass
class UtilisateurEntity:
	id: int | None
	identifiant: str | None
	nom_complet: str | None
	role: str | None
	email: str | None
	mot_de_passe: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None