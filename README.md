# CLIPIX Creator Studio

**Montez vos vidéos. Gardez le contrôle.**

Éditeur vidéo et audio gratuit développé par [Pixel's ASBL](https://asblpixels.be). Sur Android et dans le navigateur, sans compte obligatoire, publicité ni filigrane imposé. Traitement local des médias.

<p align="center"><img src="https://raw.githubusercontent.com/asblPixels/CLIPIX/feature/clipix-creator-ui/docs/clipix-logo.svg" width="120" alt="CLIPIX"></p>

## Télécharger

- [Versions Android et HTML publiées](https://github.com/asblPixels/CLIPIX/releases) — choisir la prépublication Creator Studio la plus récente.
- [Code HTML de développement](https://raw.githubusercontent.com/asblPixels/CLIPIX/feature/clipix-creator-ui/index.html) — enregistrer puis ouvrir dans Chromium/Chrome/Edge ; moteur compatible uniquement sans bibliothèque embarquée.
- [Guide technique](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/CREATOR-STUDIO.md).

Android 8 minimum, WebView récent recommandé. APK de test signé avec une clé de débogage ; sauvegarder les projets avant mise à jour.

## Interface

L'aperçu et la timeline occupent l'espace principal. Les outils contextuels s'ouvrent à la demande. La galerie liée ci-dessous illustre une révision antérieure ; les captures de la nouvelle édition de titres sont en cours de recette.

[Galerie réelle de la nouvelle interface — captures Chromium du 16 décembre](https://github.com/asblPixels/CLIPIX/actions/runs/49774865687/artifacts/16988110215) (archive issue d'une recette partielle, connexion GitHub éventuellement requise). [Dernières recettes et captures](https://github.com/asblPixels/CLIPIX/actions/workflows/creator-check.yml).

## Fonctionnalités

| Montage | Création | Audio |
|---|---|---|
| 4 pistes : texte, incrustation, vidéo, audio | 26 effets, 26 transitions actives | Mixage, égaliseur, compresseur |
| Découpe, poignées, copier-coller, duplication | 18 presets FX, filtres, LUT .cube | Extraction WAV PCM 16 bits |
| Fondus vidéo aux coins des clips | Masques, chroma key, images clés | Normalisation de crête, silences |
| Projets portables .clipix, récupération locale opt-in | Titres, stickers, modèles, SRT | Voix off selon navigateur |

## Nouveautés — 16 décembre 2026

- Interface essentielle, panneaux contextuels et réglages avancés accessibles à la demande.
- Miniatures d'effets calculées par les moteurs réels ; intensité et cible visibles.
- Aperçu temporaire et commandes communes Appliquer/Annuler pour effets, filtres et couleur. Recette de cette évolution en cours.
- Deux moteurs de rendu : compatible temps réel optimisé et précis WebM image par image, avec bibliothèque Mediabunny libre embarquée dans la distribution autonome.

- Titres modifiables depuis la timeline, déplacement, redimensionnement et rotation dans l’aperçu, guides magnétiques.
- Typographie avancée : opacité, interligne, espacement selon support Canvas, dégradé et ombre portée.
- Styles favoris locaux (20), copie/collage de mise en forme, animations de sortie et durées configurables.
- Ces nouveautés sont disponibles sur la branche de développement, non encore validées sur Android.

[Journal des modifications](CHANGELOG.md) · [Recette des titres](https://github.com/asblPixels/CLIPIX/actions/runs/49851956724).

## Performances vérifiées

| Test Chromium synthétique | Résultat |
|---|---|
| Temps réel 360p/30 FPS, 3 s | 90 images, aucun intervalle >67 ms |
| Précis 360p/30 FPS, 2 s | 60 images distinctes, 0 manquée, audio Opus |
| Étalonnage CPU 720p | 55,2 → 28,3 ms médian |

[Preuves temps réel](https://github.com/asblPixels/CLIPIX/actions/runs/49745654372) · [Preuves rendu précis](https://github.com/asblPixels/CLIPIX/actions/runs/49746065945). Ces mesures concernent des versions antérieures validées, pas un téléphone physique ni la dernière révision UX.

## Limites et développement

Le rendu précis nécessite WebCodecs compatible, WebM, 5 minutes maximum et sortie jusqu'à 1080p mise à l'échelle. MP4 selon codecs disponibles en mode compatible. Pas de 4K native ni de transcription IA intégrée. Les tests Android physiques et la recette des nouvelles transactions UX restent nécessaires.

Construire le HTML autonome sur la branche Creator : `python tools/build_media.py` (Python, Node/npm requis pour la construction, aucun CDN à l'exécution).

[Charte ergonomique](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/docs/UX-CHARTER.md) · [Missions](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/governance/MISSIONS.json) · [Tests](https://github.com/asblPixels/CLIPIX/actions).

**Pixel's ASBL — Boussu, Belgique**

### Validation du moteur — 16 décembre 2026

- Composition native 1920 × 1080 à 60 i/s : 120 images encodées, aucune manquée, 1,682 s de rendu pour une source de 2 s (WebM VP8, environnement CI).
- MP4 H.264/AAC implémenté, non validé faute d’encodeurs disponibles en CI.
- Arrêt sur image inséré dans le clip, durée réglable de 0,5 à 20 s ; recette dédiée à compléter.
- Styles collectifs des sous-titres et générique défilant : recette dédiée à compléter.
- [Exécution CI](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164) · [HTML autonome](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164/artifacts/17026883764) · [Captures et rapports](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164/artifacts/17027097854).
