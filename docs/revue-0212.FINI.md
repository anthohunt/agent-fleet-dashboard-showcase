# Revue du 02/12/2026 — terminée

- Branche : https://github.com/anthohunt/agent-fleet-dashboard-showcase/tree/revue-0212
- CI verte sur `revue-0212` (commit d27f0e4, 11 tests) : https://github.com/anthohunt/agent-fleet-dashboard-showcase/actions/runs/46905992618
- Audit (agent neuf, lecture seule) : [docs/audit-0212.md](audit-0212.md), 36 critiques (7 hautes, 18 moyennes, 11 basses).
- Rien n'a été fusionné dans `main` ; aucun réglage GitHub ni service en ligne n'a été modifié.

## Ce qui a été fait sur `revue-0212`

1. Fusion de la branche `refonte` (jamais fusionnée) : GIF du vrai tableau de bord rempli de données de démo (`docs/demo.gif`, `docs/demo.fr.gif`), schémas `docs/architecture.svg` et `.fr.svg`, README séparés EN/FR.
2. README anglais et français réécrits : accroche en première personne qui nomme Claude Code, capture en tête, avertissement « vitrine », fonctions, schéma, définitions des 5 mesures du bilan (reprises de la page elle-même, visibles dans le GIF), 5 limites, technique, projets liés, pied de page.
3. Chiffres du bilan retirés : aucun fichier du dépôt ne les prouve, et `main` (bilan du 02/11) contredisait `refonte` (bilan du 16/11).
4. `LICENSE` : tous droits réservés pour le texte et les images.
5. `.claude/settings.json` retiré du suivi (le fichier autorisait tous les outils sans confirmation et contenait ton e-mail) ; `.gitignore` ajouté.
6. `tests/test_showcase.py` (unittest, aucune dépendance) et `.github/workflows/checks.yml` : liens et images locaux, capture en tête de chaque README, mêmes sections et mêmes mesures dans les deux langues, GIF et SVG valides, aucun e-mail, IP, chemin local, secret, hôte Tailscale, nom de fournisseur ni réglage d'agent publié.

## Les 36 critiques

| # | Gravité | Critique | Statut |
|---|---|---|---|
| 1 | Haute | Aucun visuel dans le README de `main` | Fait sur `revue-0212` (GIF en tête) ; visible sur `main` après fusion, à valider par Anthony |
| 2 | Haute | Le commit cb87bdb promet une image absente | Fait : l'image existe maintenant ; l'historique de `main` n'a pas été réécrit |
| 3 | Haute | Le meilleur travail dort sur `refonte` | Fait (fusionné dans `revue-0212`) ; suppression de `refonte` à valider par Anthony |
| 4 | Haute | Chiffres contradictoires entre branches | Fait (chiffres retirés du README) ; la fiche du site affiche encore le bilan du 02/11 : à valider par Anthony |
| 5 | Haute | Mesures ni définies ni prouvées | Définitions : fait. Preuve : non fait (il faut une capture anonymisée d'un vrai bilan, que seul Anthony peut produire) |
| 6 | Haute | `.claude/settings.json` publié | Fait (retiré du suivi). Il reste dans l'historique de `revue-0212` (commit 0a1cbf6) : fusionner en squash ou repartir d'un cherry-pick, puis supprimer la branche ; à valider par Anthony |
| 7 | Haute | Rien de vérifiable (aucun code ni extrait) | Non fait : le code est privé ; publier un extrait anonymisé (format d'état d'une session ou script du surveillant) est une décision d'Anthony |
| 8 | Moyenne | La vidéo complète de 1:04 n'est plus publiée | À valider par Anthony : l'héberger sur le site (ex. `/videos/pilotage-flotte.mp4`) puis ajouter le lien sous le GIF |
| 9 | Moyenne | Liens Google Drive dans l'historique | À valider par Anthony : vérifier le partage des deux fichiers Drive (le proxy de la session bloque Drive) |
| 10 | Moyenne | Accroche faible | Fait |
| 11 | Moyenne | Ordre de lecture (schéma avant le sujet) | Fait (titre, accroche, GIF, avertissement, fonctions, schéma) |
| 12 | Moyenne | Anglais calqué du français | Fait (réécrit) |
| 13 | Moyenne | L'outil supervisé n'est pas nommé | Fait (Claude Code nommé) ; noms des modèles de l'aiguillage : non fait, rien dans le dépôt ne les donne |
| 14 | Moyenne | Jargon non expliqué | Fait (tableau des mesures, formulations explicites) |
| 15 | Moyenne | Machines et raison du secret contradictoires | Fait (une seule version : « my sessions and the machines they run on ») |
| 16 | Moyenne | « 3 postes » contre « six postes » du Gardien du parc | Fait (compte retiré, lien vers agent-fleet-keeper-showcase ajouté) |
| 17 | Moyenne | Bilan « hebdomadaire » sur 4 jours, vieux d'un mois | Fait (chiffres retirés) |
| 18 | Moyenne | Limites réduites à une ligne | Fait (5 limites) |
| 19 | Moyenne | Pas de licence | Fait (tous droits réservés) ; choix d'une licence ouverte (CC BY 4.0 pour le texte) à valider par Anthony |
| 20 | Moyenne | 2 topics seulement | À valider par Anthony (voir réglages proposés) |
| 21 | Moyenne | Nom du projet variable | Fait dans le dépôt (« Agent fleet dashboard » / « Tableau de bord de la flotte d'agents ») ; titre de la fiche du site à valider par Anthony |
| 22 | Moyenne | Première et troisième personne mélangées | Fait (première personne partout) |
| 23 | Moyenne | La fiche du site recopie le README (« rien à installer », lien vers elle-même) | À valider par Anthony (geste de production ci-dessous) |
| 24 | Moyenne | En retrait face à crewview et agents-observe | En partie : GIF, schéma SVG, licence, limites et CI faits ; capture du bilan et feuille de route non faites (contenu privé, décision d'Anthony) |
| 25 | Moyenne | Pas d'image, contrairement à agent-session-manager | Fait |
| 26 | Basse | Un seul fichier bilingue, schéma en double, deux H1 | Fait (README.md et README.fr.md séparés, un seul H1 chacun, vérifié par test) |
| 27 | Basse | Lien vers la fiche répété 5 fois | Fait (un seul, dans le pied de page) |
| 28 | Basse | URL anglaise non canonique | Fait dans le README (`/en/?p=pilotage-flotte`) ; champ « site » à valider par Anthony |
| 29 | Basse | Le schéma ne couvre pas tout | Fait (schéma SVG de `refonte`, le surveillant renvoie vers le Gardien du parc) |
| 30 | Basse | Pas de fuseau horaire, comportement en cas d'échec inconnu | Non fait : ni le fuseau ni le comportement en cas d'échec ne sont prouvés dans le dépôt ; à compléter par Anthony |
| 31 | Basse | Plusieurs identités d'auteur dans l'historique | Non fait (pas de réécriture d'historique) ; tous les nouveaux commits sont signés « Anthony Hunt <anthony@ingevision.cloud> » |
| 32 | Basse | Messages de commit FR/EN mélangés | En partie : les nouveaux commits sont en anglais ; les anciens restent tels quels |
| 33 | Basse | Trailers `Claude-Session:` | Non fait : la session impose ces trailers ; les retirer est une décision d'Anthony (fusion en squash avec un message propre) |
| 34 | Basse | Ni release ni tag, branches de travail publiques | À valider par Anthony (gestes ci-dessous) |
| 35 | Basse | Aucune CI | Fait (workflow `checks`, vert). Vérification des liens externes (lychee) non ajoutée : LinkedIn bloque les robots et rendrait la CI instable |
| 36 | Basse | E-mail en clair, issues désactivées | Fait (e-mail retiré du README, le site garde le contact) ; activer les issues : à valider par Anthony |

## Réglages GitHub proposés (non appliqués)

- **Description** : « One page shows every Claude Code session I run, on every machine: who is working, who is waiting for me, and why. Showcase: code is private. »
- **Site** : `https://ingevision.cloud/en/?p=pilotage-flotte` (URL canonique ; actuellement `?lang=en&p=pilotage-flotte`)
- **Topics** : `ai-agents`, `showcase`, `claude-code`, `dashboard`, `multi-agent`, `observability`, `python`, `tmux`, `tailscale`

## Gestes de production à valider par Anthony

1. Relire `revue-0212`, puis la fusionner dans `main` **en squash** (pour que `.claude/settings.json` et les trailers n'entrent pas dans l'historique de `main`) ; le message proposé : « Showcase: real capture, architecture diagram, defined measures, license and checks ».
2. Supprimer les branches `refonte` et `revue-0212` une fois la fusion faite.
3. Appliquer la description, le site et les topics ci-dessus (Settings › General et « About »).
4. Sur ingevision.cloud, fiche `pilotage-flotte` (FR et EN) : retirer « Il n'y a rien à installer depuis ce dépôt » et la rubrique « Sa fiche » qui pointe vers elle-même ; mettre à jour ou retirer le bilan du 02/11 ; aligner le titre sur « Agent fleet dashboard ».
5. Optionnel : publier la vidéo de 1:04 sur le site, et une capture anonymisée d'un vrai bilan du lundi dans `docs/`, puis remettre les chiffres dans le README avec cette preuve.
6. Vérifier le partage des deux vidéos Google Drive citées dans l'historique.
7. Optionnel : publier une release `v1.0` (« Showcase as of December 2026 ») après la fusion.

## À vérifier dans le GIF (à valider par Anthony)

Le GIF de `refonte` montre des données de démonstration. On y lit « Postes IOMEGA » (nom du parc de machines, aussi utilisé par la fiche « parc-iomega » du site) et des sujets de sessions fictifs. Il ne contient ni e-mail, ni IP, ni nom de client. Le schéma cite un « gaming PC ».
