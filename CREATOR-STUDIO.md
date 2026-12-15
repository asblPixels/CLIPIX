# CLIPIX Creator Studio

Refonte UX originale, inspirée des principes d'organisation de Filmora et CapCut : accès aux médias et outils, aperçu, inspecteur contextuel et timeline. Aucun code, média, marque ou thème propriétaire réutilisé.

## Parcours simple

1. **Importer des médias** au démarrage : les images et vidéos importées sont automatiquement ajoutées à la timeline vide.
2. Choisir un clip. Utiliser les raccourcis **Remplir/Ajuster**, **Pivoter 90°**, **Couleur**, **Effets**.
3. Choisir un modèle visuel de texte, filtre ou transition. Les vignettes de filtres utilisent le média sélectionné ou une image synthétique locale.
4. Le bouton **Avancé** ouvre les réglages détaillés. Le mode essentiel conserve les fonctions usuelles ; les sections spécialisées restent dépliables.
5. Exporter : Standard, Réseaux, Haute qualité ou Audio WAV. Le ratio choisi dans le projet reste inchangé.

## Autres nouveautés

- Thèmes clair et sombre (préférence locale).
- Recherche et filtrage des médias, ajout par + ou double-clic.
- Comparaison avant/après des FX et de l'étalonnage (aperçu seulement, pas d'effet sur l'export).
- Aimant pour déplacer les textes et audios, ajustement automatique du zoom de la timeline.
- Disposition responsive, navigation horizontale, inspecteur mobile.
- Fonctions et codecs de Pro Studio conservés.

## Validation

Syntaxe JavaScript vérifiée ; suite Chromium et captures réelles via GitHub Actions. Ne pas considérer les tests en attente comme réussis. APK précédent inchangé ; cette branche est un test web.

## Montage enrichi : incrustation et projet portable

- Piste Incrustation : ajoutez une image/vidéo avec le bouton ▧ d'un média ou par glisser-déposer sur cette piste. Par défaut, l'incrustation apparaît en petit dans l'angle inférieur droit, son coupé.
- Sélectionnez l'incrustation puis ouvrez Avancé : position X/Y, zoom, rotation, opacité, découpe, animation, étalonnage et FX. La piste permet également déplacement, découpe et duplication. Les superpositions peuvent se chevaucher ; les plus récemment ajoutées passent au-dessus.
- Fond vert : activez Supprimer une couleur dans Incrustation / fond vert, choisissez la couleur puis ajustez tolérance et douceur. Le traitement par distance de chrominance réduit le vert résiduel ; pas de segmentation IA.
- Projet → Enregistrer : archive locale .clipix avec médias d'origine, montage, paramètres, LUT 3D utilisées et position de lecture. Projet → Ouvrir restaure le montage. Limites : 250 Mio de médias, en-tête 32 Mio, 500 médias maximum à la réouverture, 1 000 objets maximum par piste, durée principale limitée à 10 h. Aucun compte ni serveur.
- Sur Android, la sauvegarde du fichier de projet dépend de la prise en charge du type de fichier par le pont natif ; non testée sur appareil. Utilisez la version web pour les projets portables en attendant la validation Android.
- La première suite Chromium Creator Studio est réussie (run 49645422186). Les nouvelles fonctions déclenchent une suite enrichie : vérification des pixels du chroma key, sauvegarde et restauration après suppression d'une incrustation, en plus de l'export WAV et des contrôles précédents. Résultat à consulter dans Actions.
