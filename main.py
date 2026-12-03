import json
from pathlib import Path

FICHIER_SAUVEGARDE = Path("taches.json")


def charger_taches() -> list[dict]:
    if not FICHIER_SAUVEGARDE.exists():
        return []
    try:
        with FICHIER_SAUVEGARDE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def sauvegarder_taches(taches: list[dict]) -> None:
    try:
        with FICHIER_SAUVEGARDE.open("w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f"Avertissement : impossible de sauvegarder les tâches ({exc}).")


def ajouter_tache(taches: list[dict]) -> None:
    titre = input("Titre de la nouvelle tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches(taches)
    print("Tâche ajoutée.")


def afficher_taches(taches: list[dict]) -> None:
    if not taches:
        print("Aucune tâche enregistrée.")
        return
    print("\n--- Liste des tâches ---")
    for idx, tache in enumerate(taches, start=1):
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{idx}. [{etat}] {tache.get('titre', '')}")


def rechercher_taches(taches: list[dict]) -> None:
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    if not mot_cle:
        print("Veuillez saisir un mot-clé non vide.")
        return
    resultats = [
        (idx, t)
        for idx, t in enumerate(taches, start=1)
        if mot_cle in t.get("titre", "").lower()
    ]
    if not resultats:
        print("Aucune tâche correspondante.")
        return
    print("\n--- Résultats de recherche ---")
    for idx, tache in resultats:
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{idx}. [{etat}] {tache.get('titre', '')}")


def demander_numero_tache(taches: list[dict], action: str) -> int | None:
    if not taches:
        print(f"Impossible de {action} : la liste des tâches est vide.")
        return None
    afficher_taches(taches)
    saisie = input(f"Numéro de la tâche à {action} : ").strip()
    if not saisie.isdigit():
        print("Entrée invalide : veuillez saisir un numéro de tâche.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Numéro inexistant ({numero}). Aucune modification effectuée.")
        return None
    return numero - 1


def afficher_menu() -> None:
    print("\n=== Gestionnaire de tâches (V2) ===")
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("7. Quitter")


def main() -> None:
    taches = charger_taches()
    actions = {
        "1": ("ajouter", ajouter_tache),
        "2": ("afficher", afficher_taches),
        "3": ("rechercher", rechercher_taches),
    }
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "7":
            sauvegarder_taches(taches)
            print("Au revoir.")
            break
        action_item = actions.get(choix)
        if action_item is None:
            print("Choix invalide. Veuillez sélectionner une option entre 1 et 7.")
            continue
        _, fonction = action_item
        fonction(taches)


if __name__ == "__main__":
    main()
