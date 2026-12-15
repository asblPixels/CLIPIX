# Clipix — FX Studio (version web de test)

Cette branche prolonge la version web testée par l'utilisateur. L'APK n'est pas modifié.

## Utilisation
1. Ouvrir index.html dans Chrome ou Edge.
2. Importer une vidéo ou une image, puis l'ajouter à la timeline.
3. Sélectionner le clip et ouvrir l'onglet Effets.
4. Ajouter un ou plusieurs modules ou choisir un preset combiné.
5. Ajuster l'intensité (0–100 %), désactiver ou réordonner les modules.
6. Lire puis exporter. Les effets sont rendus dans le canvas enregistré par le moteur existant.

## Catalogue
15 modules : vignette, grain argentique, bandes cinéma, fuite de lumière, glow/diffusion, tremblement caméra, zoom pulsé, miroir, glitch, déphasage chromatique (superposition teintée, pas séparation des canaux RGB), pixelisation, VHS/scanlines, neige, pluie, particules lumineuses.

10 presets combinés : Film cinéma, Action dynamique, Vintage 1980, Cyberpunk, Souvenir doré, Hiver, Nuit pluvieuse, Noir dramatique, Social punch, Rêve lumineux.

18 filtres couleur au total (dont 10 nouveaux), 10 transitions actives (dont 6 nouvelles : balayage, iris, fondu blanc, flash, glissement vertical, ouverture centrale), 9 modèles de texte au total et 3 animations supplémentaires.

Les préréglages couleur sont des approximations créatives par filtres Canvas, pas des LUT professionnelles. Aucun plugin propriétaire n'est intégré.

## Presets personnalisés
Enregistrer JSON exporte les paramètres du clip (colorimétrie et chaîne FX). Importer JSON restaure un fichier au format clipix.fx/1. Les identifiants de module sont vérifiés sur une liste autorisée, ainsi que les valeurs numériques. Le format n'exécute aucun JavaScript. Les modules sont intégrés au moteur et ne sont pas des plugins OFX/VST externes.

## Vérification
- Syntaxe JavaScript compilée sans exécution DOM.
- 15 modules et 10 combinaisons exécutés sur un contexte Canvas simulé, sans exception.
- 10 presets validés ; quatre cas JSON invalides rejetés.
- Code d'importation, découpage, lecture audio et export identique à la branche web validée.
- À tester dans un navigateur réel : rendu visuel des effets, enchaînement, désactivation, intensité, réordonnancement, annulation/rétablissement, import/export de preset, export MP4 avec audio, performance sur clips longs et sur mobile.
- Tester sans effet, puis avec un seul effet, puis avec plusieurs effets cumulés. Vérifier l'export dans un lecteur externe.

Les effets complexes utilisent des surfaces Canvas intermédiaires réutilisées. Les performances dépendent du navigateur, de la résolution et du matériel. L'APK Android n'a pas été reconstruit.
