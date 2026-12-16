# Refonte P0 — retour utilisateur du 16 décembre 2026

La démonstration HTML est refusée pour lenteur, ergonomie, tactile, glisser-déposer, validation/annulation et export. Les tests synthétiques précédents ne constituent pas une recette utilisateur. Suspendre les fonctionnalités secondaires et les builds APK jusqu'à validation.

## UX
- Interface tactile d'abord, cibles 48 dp, barre contextuelle basse, aperçu et timeline prioritaires.
- Pointer Events, capture du pointeur, appui prolongé pour déplacement, poignées de trim, pincement zoom, annulation pointercancel; alternative clavier/souris.
- Transaction par geste, aperçu non destructif, Appliquer/Annuler explicites, historique undo/redo accessible. Ne pas remplacer les objets sélectionnés lors d'une annulation.

## Performance
- Aperçu adaptatif 360/540/720p indépendant de la résolution finale; proxies facultatifs; limiter décodages et caches.
- Mesurer latence geste/affichage, p95 frame time, mémoire, images perdues sur appareil physique et montage 60 s multi-clips. Cibles initiales: 30 fps aperçu, p95 <= 33 ms sur matériel de référence à définir, réponse visuelle <= 100 ms.
- Export hors thread UI si possible, progression/annulation, écriture incrémentale, vérification A/V et codecs.

## Architecture codecs
- HTML autonome: WebCodecs selon capacités, WebM fallback; pas de DirectShow/K-Lite/CCCP dans navigateur. FFmpeg WASM à évaluer, pas de promesse de vitesse.
- Android: prototype Media3 Transformer / MediaCodec / GPU, comparer au moteur WebView sur appareil physique.
- Windows: prototype FFmpeg natif et accélération matérielle disponible (QSV/NVENC/AMF), fallback logiciel. Audit licences LGPL/GPL et brevets avant distribution. https://ffmpeg.org/legal.html
- Préserver format projet et fonctionnalités existantes; aucune fusion ni livraison stable avant recette.

## Critères de sortie
Import, glisser-déposer tactile, trim, effet aperçu/annulation/application, undo/redo, export 1080p30/60, annulation export, sauvegarde/réouverture. Tests navigateur et physiques séparés. Les objectifs ne sont pas des résultats acquis.
