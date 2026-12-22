# Historique des versions

## [Non publié]

### Sécurité

- Un site ouvert dans le navigateur ne peut plus envoyer de requêtes à l'app ni lire ses données : seules l'interface
  de l'app et Studio Dock sont acceptés (`backend/securite.py`, le même module que dans Studio Dock).

### Modifié

- `studiodock_ia` n'est plus copié dans l'app : il vient du paquet partagé `studiodock-contrat` (Studio Dock).
  Workflow « Mises à jour de la suite » : chaque jour, PR automatique si Night Navy ou ce contrat ont une nouvelle
  version (tests passés, sans changement de version).
### Ajouté

- Workflows GitHub : tests à chaque push, fabrication de l'exe, et release automatique à la fusion d'une PR qui
  change de version (`scripts/bump_version.py`).

## [0.1.0]

- Première version, créée depuis le modèle d'app de la suite Studio Dock.
