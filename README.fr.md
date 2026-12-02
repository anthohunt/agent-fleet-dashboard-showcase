[English](README.md) · **Français**

# Tableau de bord de la flotte d'agents

**Une page montre toutes les sessions Claude Code que je fais tourner, sur toutes mes machines : qui travaille, qui m'attend, et pourquoi.**

![Le tableau de bord, avec des données de démonstration : les sessions et ce qu'elles attendent, les postes partagés, l'évaluation sur 7 jours, puis la régénération suivante et la vue téléphone](docs/demo.fr.gif)

*La vraie page, remplie de données de démonstration.*

> **Dépôt vitrine.** Le code et les données sont privés : ils décrivent mes sessions et les machines qui les portent. Ce dépôt contient la description, une capture de la vraie page et le schéma d'architecture. Il n'y a rien à installer.

## Ce qu'il fait

- **Sessions.** Chaque session du serveur, du portable, de la tour et des postes partagés, avec son état (travaille, attend, en pause, machine injoignable), depuis combien de temps, et un point en deux lignes : où elle en est, ce qu'elle attend de moi.
- **Aiguillage.** Une demande va à la session ouverte qu'elle concerne, ou en ouvre une avec un modèle et un niveau d'effort de raisonnement choisis selon la difficulté (simple, moyenne, difficile).
- **Décisions communes.** Une règle qui vaut partout est diffusée une fois, puis injectée dans chaque session, sur chaque machine.
- **Annonces vérifiées.** Chaque message qui annonce un résultat est revérifié aussitôt par un agent neuf qui ne peut que lire. S'il conteste le résultat, la session a droit à une correction.
- **Bilan de la semaine.** Chaque lundi à 8 h, une ligne par session ; les mesures sont définies plus bas.
- **Ménage.** Les sessions du serveur dont le lien de pilotage à distance est coupé depuis une heure sont fermées ; le contrôle passe toutes les 10 minutes.

La page se régénère toutes les 5 minutes et n'est joignable que par Tailscale. Elle montre aussi la mémoire libre du serveur et les postes partagés, avec qui les a réservés.

## Architecture

![Architecture : le propriétaire s'adresse au manager, qui aiguille vers les sessions d'agents ; les sessions répondent au propriétaire, un vérificateur neuf dans chaque session contrôle ses annonces ; le tableau de bord lit l'état des sessions toutes les 5 minutes et sert la page par Tailscale](docs/architecture.fr.svg)

## Ce que mesure le bilan

Ce sont les définitions affichées sur la page elle-même (voir la capture ci-dessus).

| Mesure | Définition |
|---|---|
| Autonomie | Part du temps où l'agent travaille plutôt que d'attendre une réponse. |
| Relances | Mes messages du type « alors ? », « continue », « reprends ». |
| Rétractations | L'agent revient sur ce qu'il avait affirmé. |
| Contestations | Le vérificateur neuf a contesté un résultat annoncé. |
| Renvois | L'agent me rend la main en me demandant un test ou un geste. |

Les étapes automatiques des pipelines sont comptées à part : elles attendent leur orchestrateur, pas moi.

## État et limites

- **En service** depuis le 29/10/2026.
- **L'évaluation ne lit que les conversations tenues sur le serveur** : les sessions du portable et des postes apparaissent sur la page mais ne sont pas mesurées.
- **Le vérificateur accorde une correction.** Il attrape une annonce qui ne tient pas ; il ne prouve pas qu'une annonce acceptée est juste.
- **Un seul propriétaire.** La page, l'aiguillage et le bilan sont faits pour une personne ; il n'y a pas de vue multi-utilisateur.
- **Interface en français seulement.**

## Technique

Python et cron (page, aiguillage, résumés, bilan), TypeScript (extensions de Claude Code pour les décisions communes et la vérification), tmux, Tailscale, HTML et CSS simples.

## Projets liés

- [Manager des sessions](https://github.com/anthohunt/agent-session-manager) : la tournée des sessions elles-mêmes (relances, fermetures, tableau de délégation).
- [Gardien du parc](https://github.com/anthohunt/agent-fleet-keeper-showcase) : prête les postes de calcul partagés et les répare.

---

**Anthony Hunt**, ingénieur IA à Albi · [Fiche du projet](https://ingevision.cloud/?p=pilotage-flotte) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Textes et images © 2026 Anthony Hunt, tous droits réservés ; voir [LICENSE](LICENSE).
