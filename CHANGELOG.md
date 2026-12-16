# Journal des modifications — CLIPIX

## Non publié — 16 décembre 2026

### Ajouts
- Édition des titres depuis la timeline avec aperçu et validation/annulation.
- Déplacement, redimensionnement, rotation et guides de centrage.
- Opacité, interligne, espacement des lettres (selon Canvas), ombres et dégradés.
- Styles favoris locaux et copie/collage de mise en forme.
- Durées d’animation configurables et animations de sortie.
- Persistance des nouveaux paramètres dans les projets .clipix.

### Moteur vidéo
- Composition native à la résolution de sortie ; 1080p60 WebM validé : 120 images sur 120, zéro image manquée, 2,69 s de rendu pour 2 s de vidéo.
- Export MP4 H.264/AAC implémenté ; encodeurs indisponibles en CI, validation effective en attente.
- Génériques défilants, styles collectifs des sous-titres, arrêt sur image et rampes segmentées : recette spécifique à poursuivre.
- [Recette HD60 nº 68](https://github.com/asblPixels/CLIPIX/actions/runs/49853813528).

### Qualité
- Tests de régression ajoutés ; [exécution nº 60](https://github.com/asblPixels/CLIPIX/actions/runs/49851956724).
- Validation Android physique et captures actualisées encore nécessaires.
- Aucune nouvelle version APK déclarée pour ces changements.

## Jalons antérieurs
- Interface simplifiée et panneaux contextuels.
- Fondus vidéo par poignées, découpe, duplication et presse-papiers.
- Moteur temps réel optimisé et rendu précis WebM image par image.
- [Historique des distributions](https://github.com/asblPixels/CLIPIX/releases).

### Validation du moteur — 16 décembre 2026

- Composition native 1920 × 1080 à 60 i/s : 120 images encodées, aucune manquée, 1,682 s de rendu pour une source de 2 s (WebM VP8, environnement CI).
- MP4 H.264/AAC implémenté, non validé faute d’encodeurs disponibles en CI.
- Arrêt sur image inséré dans le clip, durée réglable de 0,5 à 20 s ; recette dédiée à compléter.
- Styles collectifs des sous-titres et générique défilant : recette dédiée à compléter.
- [Exécution CI](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164) · [HTML autonome](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164/artifacts/17026883764) · [Captures et rapports](https://github.com/asblPixels/CLIPIX/actions/runs/49857720164/artifacts/17027097854).
