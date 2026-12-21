# Clipix (fork de Concat) : audit et pistes d'amélioration

Base : Concat 0.2.14 (AGPL-3.0, Rust, Slint, FFmpeg, whisper, ONNX). Le projet a été
cloné tel quel, puis renommé en Clipix.

## 1. Ce qui a été renommé

| Élément | Avant | Après |
|---|---|---|
| Titre de la fenêtre | Concat | Clipix |
| Textes de l'interface (27 langues) | « Concat » | « Clipix » (sauf « Concat Hub » et les liens GitHub) |
| Langue au premier lancement | anglais | **français** (modifiable dans Réglages) |
| Programme | `concat` | `clipix` |
| Dossiers de l'utilisateur | `app.concat.editor` | `be.asblpixels.clipix` (séparés d'un Concat installé) |
| Dossier des projets | `~/Bureau/Concat` | `~/Bureau/Clipix` |
| Icône | logo Concat | logo Clipix (4 carrés) |
| Mise à jour automatique | télécharge Concat | **coupée** (elle aurait remplacé Clipix par Concat) |
| Nom pour les agents IA (MCP) | Concat | Clipix |
| Crédit | — | « Propulsé par Concat (Powered By Concat) » sur l'accueil |

Ce qui n'a pas été renommé, volontairement : les noms internes du code (`concat-core`,
`concat-media`…), soit environ 380 000 lignes. L'utilisateur ne les voit jamais, et
les changer rendrait impossible la récupération des corrections de Concat.

Restes à traiter :
- **Fichiers d'empaquetage** (`assets/linux`, `assets/windows`, `assets/brand`) :
  noms `.desktop`, `.rpm` et `.deb`, logos SVG.
- **Carte « Concat Hub »** de l'accueil : elle renvoie vers concatapp.com. Il faut
  soit la remplacer par une carte Pixel's ASBL, soit la retirer.
- **Journaux techniques** : ils affichent encore « Concat 0.2.14 ».
- **Liens « Signaler un problème », « GitHub » et « Discord »** : ils pointent vers
  Concat. Il faut les faire pointer vers asblPixels.

## 2. Ce que Clipix a déjà (grâce à Concat)

- **Sous-titres automatiques** (whisper, en local), import et export SRT,
  suppression des mots de remplissage.
- **Voix :**
  - isolation de la voix, réduction du bruit, voix off ;
  - effets de voix (robot, téléphone…) ;
  - synthèse vocale et clonage de voix.
- **Image :**
  - détourage automatique, fond vert, masques ;
  - images clés avec éditeur de courbes ;
  - stabilisation, amélioration jusqu'à 2K.
- **Bibliothèque :** plus de 100 effets, filtres et transitions, 25 effets
  sonores, LUT, autocollants.
- **Animations** d'entrée, de sortie et en boucle ; rampes de vitesse, arrêt sur
  image, lecture à l'envers.
- **Rythme :** détection du tempo, découpe sur le rythme, montage calé sur la musique.
- **Modèles :** on peut enregistrer ses propres modèles avec des emplacements à remplir.
- **Montage :** pistes multiples, plusieurs timelines, timeline magnétique,
  modes de fusion.
- **Import** de projets CapCut.
- **Export :** H.264, HEVC et AV1, jusqu'à la 4K 60 i/s en 10 bits ; proxys pour
  un montage fluide.
- **Automatisation :** serveur MCP et API JSON-RPC.
- **Plateformes :** Linux, Windows, macOS et Android.

## 3. Ce qui manque par rapport à CapCut (à ajouter)

Classé par intérêt pour le public de Pixel's ASBL (débutants, écoles, associations).

### Priorité haute : utile tout de suite, effort modéré
1. **Modèles prêts à l'emploi fournis avec l'application.** Le système de modèles
   existe, mais la liste est vide au départ. Il faut livrer 10 à 15 modèles
   (anniversaire, promo, story, avant/après, tutoriel, annonce d'événement…).
   C'est la fonction n° 1 de CapCut pour les débutants. Effort : du contenu, pas de code.
2. **Recadrage automatique vers 9:16.** Passer une vidéo 16:9 en Story ou Reel en
   suivant le sujet. Le détourage et la détection de personnes existent déjà ;
   il « suffit » de les brancher sur le recadrage.
3. **Suppression automatique des silences.** Le texte des sous-titres permet déjà
   de retirer les mots de remplissage ; on ajoute un bouton « Couper les blancs »
   basé sur le niveau sonore.
4. **Atténuation automatique de la musique sous la voix.** Baisser la musique
   quand quelqu'un parle. Indispensable pour les tutoriels et les annonces.
5. **Effet Ken Burns en un clic sur les photos.** Zoom et déplacement lents
   automatiques. Les images clés existent ; il manque le préréglage.
6. **Assistant « première vidéo ».** À l'accueil : choisir le format, importer,
   puis un modèle, et c'est prêt. L'interface de Concat est puissante mais dense
   pour un débutant.

### Priorité moyenne
7. **Traduction des sous-titres** (FR, NL, EN, AR…), par exemple avec un modèle
   local (NLLB/Marian via ONNX). Très utile en Belgique (FR/NL) et pour les
   familles allophones.
8. **Bibliothèque de musiques libres** intégrée (CC0 ou Free Music Archive),
   téléchargée une fois puis utilisable hors ligne.
9. **Suivi de mouvement**, pour qu'un texte ou un autocollant suive un objet.
10. **Enregistrement d'écran et de webcam** directement dans Clipix, pour les
    tutoriels, les formations et les cours MAO.
11. **Export GIF et export audio seul** (MP3 ou WAV), par exemple pour un podcast.
12. **Préréglages d'export par réseau** : TikTok, Reels, YouTube Shorts,
    Facebook, WhatsApp (avec une limite de poids).

### Priorité basse
13. **Multicaméra** : synchroniser plusieurs prises par le son.
14. **Ralenti fluide** par interpolation d'images.
15. **Doublage IA** : traduction, puis synthèse vocale de la voix clonée.
16. **Mode « école »** : interface simplifiée, sans compte ni réseau, avec un
    verrou sur les réglages. Lien avec le projet Vigie Classes.

## 4. Améliorations techniques

- **Construction hors ligne.** ONNX Runtime se télécharge par défaut depuis
  cdn.pyke.io. Il faut utiliser le script NuGet de la CI (`scripts/ci/onnxruntime.sh`)
  avec `ORT_LIB_LOCATION`, comme fait ici, et l'écrire dans le README.
- **Paquet Fedora (.rpm) au nom de Clipix**, à partir de la recette existante
  dans `assets/linux`.
- **Taille.** Le binaire fait environ 400 Mo, plus FFmpeg et ONNX Runtime. Le
  profil `app` (LTO complet, suppression des symboles) le réduit nettement.
- **Mises à jour propres à Clipix.** Rebrancher `updates.rs` sur les versions du
  dépôt `asblPixels/Clipix` au lieu de les couper.
- **Suivre Concat.** Garder Concat comme remote `upstream` et fusionner ses
  corrections régulièrement. C'est pour cela que les noms internes restent inchangés.
- **Licence AGPL.** Tout Clipix distribué doit être accompagné de ses sources
  complètes, et la mention « Powered By Concat » doit rester.

## 5. Prochaine étape proposée

Faire les points 1 à 5 de la priorité haute dans l'ordre, puis terminer le
renommage de l'empaquetage pour produire un `.rpm` Clipix pour Fedora.
