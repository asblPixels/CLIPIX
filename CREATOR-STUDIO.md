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

## Correctif d'affichage mobile

- Conteneur limité à la hauteur de la fenêtre visible, zones de sécurité Android/iOS incluses.
- Panneaux redimensionnables sans hauteur minimale cumulée qui dépasse l'écran ; disposition spécifique en paysage.
- Aperçu ajusté au panneau disponible, sans changer les dimensions de rendu ou d'export.
- Barre supérieure compacte : options secondaires accessibles par « ⋯ », onglets et commandes de timeline défilables localement.
- Boîtes de dialogue limitées à la hauteur et largeur disponibles.
- Suite de régression : 320×480, 360×640, 390×844, 430×932, 844×390 et 932×430 ; quatre rapports de projet par taille. Vérifie les rectangles des éléments et la fenêtre d'export, pas seulement la largeur du document.
- Validation précédente des incrustations, du chroma key et de la restauration de projet réussie dans Chromium (run 49646693130). Correctif d'affichage : [nouvelle suite de tests](https://github.com/asblPixels/CLIPIX/actions/runs/49647608627).

## Creator Studio — outils sociaux et nouvelle identité

![Nouveau logo Clipix](docs/clipix-logo.svg)

- Logo vectoriel original intégré à l'interface et au favicon ; l'icône du lanceur Android de l'ancien APK n'a pas changé.
- 26 transitions actives (plus aucune), durée réglable de 0,1 à 3 secondes limitée à la durée du clip entrant. Recherche, catégories, aperçu limité à la transition et bouton entre deux clips sur la timeline.
- 26 modules FX et 18 presets combinés ; nouvelles créations : prisme, miniature, affiche graphique, traînées, reflet anamorphique et flash doux.
- 16 stickers typographiques, 6 modèles de création (format, style, transitions, titre), import/export SRT, saisie manuelle des sous-titres.
- Masques de forme : ellipse, rectangle, losange, bandes horizontale et verticale, taille/position réglables. Image fixe PNG depuis le lecteur ; forme d'onde audio réelle si la source est décodable et inférieure à 80 Mio.
- Export : profils Reels/TikTok et YouTube, choix du fichier et légende. Le format du projet n'est pas modifié silencieusement. À la fin de l'export, téléchargement et menu de partage du système si le navigateur prend en charge le partage de fichiers. Sinon : ouvrir le réseau et importer le fichier enregistré. Android WebView peut ne pas prendre en charge le partage système ; le fichier est alors disponible pour import manuel dans le réseau. Aucun compte n'est connecté ; aucune publication automatique par API n'est revendiquée.
- Correctif mobile : les tests Chromium antérieurs (run 49647777044) ont réussi sur six tailles d'écran et quatre formats vidéo. La suite actuelle ajoute le rendu des transitions, les pixels de masque, l'import/export SRT et un vrai export vidéo suivi du dialogue de partage.
- Non inclus : transcription IA, détourage IA sans fond uni, bibliothèque propriétaire CapCut, synchronisation cloud, publication OAuth directe et parité complète CapCut. La nouvelle version web conserve l'identité Clipix et les médias locaux.

## Guide, images clés et reprise de montage — évolution du 15 décembre 2026

- Guide interactif : importer, construire, personnaliser, travailler le son, exporter. Les étapes facultatives ne bloquent pas le montage.
- Repères de cadrage : zone centrale indicative dans le lecteur ; jamais intégrée à la vidéo exportée.
- Contrôles avant export : dimensions, durée, taille estimée d'après les débits demandés ; avertissements sur l'agrandissement et les limites WAV.
- Images clés multiples : zoom, rotation et positions X/Y ; interpolation douce, linéaire ou fixe. Les points sont stockés en temps source et conservés dans le fichier projet.
- Voix off locale : autorisation du microphone, enregistrement et ajout du WAV au montage. Le dialogue a été testé, mais pas la prise micro réelle. Non disponible dans le pont Android existant.
- Sauvegarde de secours : Projet → Activer la sauvegarde automatique. Une copie dans IndexedDB, limitée à 100 Mio de médias, créée après quelques secondes sans modification et lorsque le montage est à l'arrêt. En cas de fermeture, Reprendre le dernier montage ou Projet → Restaurer la copie. Ne pas activer sur un appareil partagé. Désactiver ne supprime pas la copie ; utiliser Effacer la copie. Le navigateur peut purger son stockage : conserver un fichier .clipix séparé.
- Recette Chromium antérieure : [run 49650364680](https://github.com/asblPixels/CLIPIX/actions/runs/49650364680) et [run 49650673821](https://github.com/asblPixels/CLIPIX/actions/runs/49650673821) réussis. La nouvelle copie de secours fait l'objet d'un test supplémentaire en attente.

## Outils avancés sans abonnement

Dans Mixage → Analyser le son, choisissez un clip audio ou une vidéo avec piste audio. Analyse de crête et RMS après décodage à 16 kHz, avant mixage. Normalisation de crête source vers −3, −6 ou −12 dBFS, avec gain plafonné à 2× ; il ne s'agit pas de normalisation LUFS ni d'une garantie d'absence de saturation du mix final. Détection des silences réglable (−35/−45/−55 dBFS RMS, 0,3/0,6/1 s) ; navigation vers les passages. Sur une piste audio seule, suppression réversible des passages détectés avec marge de 80 ms et mini-fondus ; les autres pistes ne sont pas décalées. Les médias d'origine sont inchangés. Limite d'analyse : source de 15 minutes et 80 Mio, décodage navigateur compatible. Pas d'IA ni de crédit requis.

La copie de secours a passé le test Chromium [49651475113](https://github.com/asblPixels/CLIPIX/actions/runs/49651475113), mission CLX-007 clôturée. Les nouveaux outils audio font l'objet d'une recette supplémentaire. Principes : pas de publicité, compte obligatoire, filigrane imposé ni abonnement pour les outils locaux.

Références concurrentielles à titre de veille, non de code repris : [Filmora Silence Detection](https://filmora.wondershare.com/silence-detection.html), [CapCut Desktop](https://www.capcut.com/resource/capcut-desktop-tutorial). Priorités futures : transcription locale, segmentation sans fond vert, nettoyage audio, recadrage intelligent, montage par rythme, traitement par lots et performances. Étudier les licences et coûts matériels avant d'intégrer un moteur externe.
