# CLIPIX — Gouvernance des agents

## Autorité et périmètre
Mehdy, pour Pixel's ASBL, conserve l'autorité finale. Le rôle ORCHESTRATEUR coordonne les contributions, arbitre les conflits, maintient le cahier des charges et valide les preuves. Les agents spécialisés ne peuvent pas modifier seuls les exigences, publier une release ou déployer en production. Ce fichier définit une procédure de travail, pas une preuve d'exécution ni un mécanisme d'autorisation GitHub.

Lire d'abord `CAHIER-DES-CHARGES.md`, `governance/MISSIONS.json` et les dernières Pull Requests. Respecter les permissions et ne jamais contourner un contrôle.

## Règles impératives
1. Une mission = une branche dédiée `agent/<specialite>/<mission>`. Partir du dernier commit intégré de la branche Creator Studio.
2. Ne pas modifier le même bloc du moteur que les autres agents sans coordination. Le fichier index.html est monolithique : isoler les modifications et transmettre les points de conflit.
3. Ne rien casser : export, audio, projet portable, mobile et montage existant restent compatibles.
4. Interface intuitive, mobile sans débordement à 320×480, mode essentiel et avancé, identité originale. Inspiration CapCut/Filmora/DaVinci, aucun code ni asset propriétaire repris.
5. Tests proportionnés aux changements. Toute régression bloquante est corrigée avant intégration. Ne jamais présenter un test en cours comme réussi.
6. Documentation et changelog à chaque livraison. Captures issues du logiciel réel uniquement.
7. Aucun secret, compte connecté, média privé ou transmission externe sans autorisation. Pas de nouvelle dépendance payante ou service externe sans accord du directeur.
8. Ne pas dégrader le fichier HTML autonome. Aucun changement de signature Android sans décision explicite.
9. Chaque PR indique mission, base SHA, modifications, tests exécutés et résultats, risques, limites, procédure de retour arrière.
10. L'orchestrateur seul recommande l'intégration après vérification ; les protections et autorisations réelles restent celles de GitHub.

## Circuit
MISSION → BRANCHE → IMPLEMENTATION → PREUVES → REVUE → INTEGRATION → VALIDATION → RELEASE.
Un agent ne valide pas seul sa propre livraison. Les missions bloquées sont signalées, pas masquées. Pas de fusion forcée, de suppression de données ou de désactivation des tests pour obtenir un feu vert.
