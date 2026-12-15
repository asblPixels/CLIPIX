# CLIPIX Creator Studio — Cahier des charges directeur

Version 1.0 — 15 décembre 2026.

## Vision
Éditeur vidéo et audio gratuit de Pixel's ASBL. Prise en main immédiate, workflow familier pour les utilisateurs CapCut et Filmora, outils avancés inspirés de DaVinci Resolve. Identité CLIPIX propre. Fonctionnement local et fichier HTML autonome, puis APK Android stable.

## Principes non négociables — direction
- Aucun compte obligatoire, aucune publicité, aucun filigrane imposé, aucun abonnement nécessaire aux fonctions locales.
- Rapidité de démarrage et de montage, interface accessible aux débutants, réglages professionnels disponibles.
- Préserver les médias sources, traitement local par défaut, aucune télémétrie ni transmission des médias non autorisée.
- Prévisualisation fidèle à l’export dans les limites du navigateur ; ne pas annoncer un codec, une résolution native ou une performance non mesurée.
- Automatiser les tâches répétitives avec contrôle et annulation par l’utilisateur.

## Exigences prioritaires
| ID | Exigence | Critère de recette |
|---|---|---|
| UX-01 | Importer, monter, personnaliser, sonoriser, exporter | Parcours guidé et actions accessibles sans formation |
| UX-02 | Mobile et paysage | Aucun débordement de panneau ou dialogue sur 320×480, 360×640, 390×844, 430×932, 844×390, 932×430 |
| UX-03 | Interface essentielle / avancée | Fonctions courantes visibles ; options expertes contextuelles |
| VID-01 | Montage et compositing | Import, découpe, recadrage, piste d'incrustation, masques, chroma key |
| VID-02 | Animation et effets | Transitions avec durée, presets, images clés, rendu cohérent aperçu/export |
| AUD-01 | Audio | Import, détachement, EQ, compresseur, fondus, mixage, WAV ; voix off si microphone compatible |
| PRO-01 | Projet portable | Sauvegarde/restauration des médias, titres, FX, LUT et animations |
| EXP-01 | Export | Vidéo+audio, vidéo muette, audio seul ; formats réellement supportés par navigateur |
| EXP-02 | Réseaux | Profils sociaux, partage natif quand disponible, import manuel de secours ; aucune fausse publication automatique |
| QA-01 | Fiabilité | Tests ciblés, régression navigateur et mobile avant release |
| DOC-01 | Documentation | README simple, captures réelles, changelog, limites explicites |
| AND-01 | Android | APK signé, versionCode croissant, certificat comparé ; test smartphone distinct du test navigateur |
| PRIV-01 | Confidentialité | Aucun envoi de médias par défaut, aucune clé API dans le HTML |
| COST-01 | Coûts | Dépendances locales et libres privilégiées ; crédit et ressources économisés |

## Prochaines priorités, sous réserve de faisabilité
P0 : stabilité, export, sauvegarde et mobile. P1 : édition plus rapide, animations, mixage, voix off, ergonomie et aide contextuelle. P2 : vitesse variable avec synchronisation fiable, sous-titres automatiques et détourage local si matériel compatible, suivi et stabilisation. P3 : intégrations sociales authentifiées après validation des permissions, coûts et conditions officielles.

La parité totale avec CapCut n'est pas revendiquée. Les modèles et outils sont originaux. Les fonctionnalités non validées restent en développement. Une recette ne peut pas être déclarée réussie sur la seule base d'une compilation.
