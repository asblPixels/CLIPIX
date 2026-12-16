# CLIPIX — Pro Studio

**Le montage vidéo et audio, simplement.**  
Un éditeur gratuit développé par **Pixel's ASBL**, conçu pour travailler directement dans le navigateur ou sur Android, sans compte ni serveur de traitement.

[![Android APK](https://img.shields.io/badge/Android-APK%20Build%202-3DDC84?logo=android&logoColor=white)](https://github.com/asblPixels/CLIPIX/releases/download/android-studio-test-2-51750e6/Clipix-Studio.apk)
[![Web](https://img.shields.io/badge/Web-HTML%20autonome-2266CC)](https://raw.githubusercontent.com/asblPixels/CLIPIX/release/android-pro-studio/index.html)
[![Release](https://img.shields.io/badge/Release-Test%20Android-orange)](https://github.com/asblPixels/CLIPIX/releases/tag/android-studio-test-2-51750e6)

<p align="center"><img src="https://raw.githubusercontent.com/asblPixels/CLIPIX/feature/clipix-creator-ui/docs/clipix-logo.svg" width="100" alt="Logo CLIPIX Creator Studio"></p>

## Creator Studio — version de développement

[Tester le nouveau HTML](https://raw.githubusercontent.com/asblPixels/CLIPIX/feature/clipix-creator-ui/index.html) (enregistrer sous, puis ouvrir dans Chrome/Edge) · [Guide Creator Studio](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/CREATOR-STUDIO.md) · [Pull Request nº 9](https://github.com/asblPixels/CLIPIX/pull/9)

Interface inspirée des workflows Filmora/CapCut, avec mode essentiel/avancé, modèles visuels, import automatique, aperçu avant/après, aimant et presets d'export. Le premier test Chromium de cette interface a réussi. Les incrustations, le fond vert, la restauration de projet et le correctif mobile ont passé les tests Chromium précédents. La dernière version ajoute 26 effets, 26 transitions, 18 presets FX, stickers, sous-titres SRT, modèles sociaux, masques, formes d'onde et partage après export (selon navigateur). La recette Chromium antérieure est réussie, notamment le rendu des transitions, les sous-titres SRT et un export vidéo avec panneau de partage. Cette branche web ne correspond pas encore à l'APK Android Build 2 présenté ci-dessous.

## 1. Démarrer

| Sur ordinateur | Sur Android |
|---|---|
| [Télécharger le HTML Pro Studio](https://raw.githubusercontent.com/asblPixels/CLIPIX/release/android-pro-studio/index.html) (clic droit → Enregistrer sous). | [Télécharger Clipix-Studio.apk](https://github.com/asblPixels/CLIPIX/releases/download/android-studio-test-2-51750e6/Clipix-Studio.apk). |
| Ouvrir le fichier `index.html` dans Chrome ou Edge. Aucun installateur nécessaire. | Ouvrir le fichier APK et autoriser l'installation depuis cette source si Android le demande. |
| Pour essayer sans média : **Test → Charger la démo**. | Android 8 ou plus récent ; WebView à jour recommandé. |

**Mise à jour Android :** le certificat de signature est identique à celui de l'APK d'origine et le versionCode passe de 1 à 2. Une installation par-dessus l'ancienne version est normalement possible. La version est une prépublication de test, non distribuée sur le Play Store.

## 2. Monter une vidéo en cinq étapes

![Interface de montage Clipix Pro Studio dans Chromium](docs/screenshots/01-montage.png)

*Capture réelle du logiciel, avec les médias synthétiques de sa démonstration intégrée.*

1. **Médias** : importer une vidéo ou une image. Cliquer sur **+** pour l'ajouter à la timeline.
2. **Couper** : cliquer sur un clip, déplacer le curseur temporel, puis cliquer sur **Couper**. Sélectionner la partie inutile et choisir **Supprimer**. Les poignées aux extrémités raccourcissent directement les clips.
3. **Audio** : importer une musique, placer la tête de lecture au début souhaité et cliquer sur **+**. Ajuster le volume et les fondus dans les propriétés.
4. **Personnaliser** : ajouter un titre, choisir un filtre, une transition ou des effets. Régler la rotation, le cadrage et le zoom dans les propriétés.
5. **Exporter** : choisir vidéo et audio, laisser le format sur Automatique, puis lancer l'export. Conserver l'onglet actif jusqu'à la fin.

### Comprendre l'interface

| Zone | Utilité |
|---|---|
| À gauche | Médias, Texte, Audio, Filtres, Transitions, Effets, Couleur, Mixage |
| Au centre | Aperçu du montage et commandes de lecture |
| À droite | Propriétés du clip sélectionné : cadrage, vitesse, volume, animation… |
| En bas | Timeline : texte, vidéo principale et audio |

Sur téléphone, toucher un clip puis utiliser le bouton **⚙** pour ouvrir les propriétés ; **✕** revient à la bibliothèque.

![Interface responsive en format mobile dans Chromium](docs/screenshots/06-mobile.png)

*Capture réelle du mode responsive web, pas une capture d'un smartphone Android.*

## 3. Donner un style cinématographique

![Bibliothèque FX avec un clip et le preset Pellicule 35 mm](docs/screenshots/02-effets.png)

Sélectionner un clip → **Effets** → choisir un preset ou un module. Les modules peuvent être combinés, activés/désactivés, réordonnés et réglés de 0 à 100 %.

- **20 effets** : grain, vignette, bandes cinéma, glow, halation approximative, focus doux, glitch, VHS, pluie, neige, particules, braises, etc.
- **14 presets combinés** : Film cinéma, Vintage 1980, Cyberpunk, Pellicule 35 mm, Portrait glamour, Épopée de feu…
- **18 filtres couleur** et **10 transitions actives** (fondu, glissement, iris, flash, balayage, etc.).

Les presets JSON permettent d'enregistrer et de réutiliser les réglages FX et filtres. Ils ne sauvegardent pas encore l'étalonnage avancé, les LUT ou le projet complet.

## 4. Corriger les couleurs

![Panneau d'étalonnage et histogramme RGB](docs/screenshots/03-couleur.png)

Sélectionner un clip → **Couleur** → choisir un look ou ajuster les curseurs. L'histogramme représente la répartition des couleurs dans l'aperçu.

| Réglage | Effet |
|---|---|
| Exposition | Éclaircit ou assombrit |
| Température / teinte | Corrige une image trop chaude, froide, verte ou magenta |
| Lift / Gamma / Gain | Ajuste les ombres, tons moyens et hautes lumières |
| Contraste / saturation | Renforce ou adoucit les écarts et les couleurs |
| Importer .cube | Applique une LUT 3D compatible (2 à 65 points par axe) |

10 looks d'étalonnage supplémentaires, dont Film print chaud, Thriller froid, Portrait doux et Monochrome argentique. Le traitement actuel est RGB 8 bits, sans gestion HDR/ACES.

## 5. Travailler le son

![Panneau de mixage avec preset Voix claire](docs/screenshots/04-mixage.png)

Sélectionner un média audio ou un clip vidéo → **Mixage**. Choisir un preset ou régler manuellement les graves, médiums, aigus, coupe-bas, panoramique et compresseur. L'indicateur affiche les crêtes du mix.

Pour récupérer le son d'une vidéo : sélectionner le clip à vitesse 1× → propriétés → **Détacher le son**. Le son est placé sur la piste audio et le clip vidéo est mis en sourdine.

Pour une voix parlée, essayer le preset **Voix claire**. Pour une musique, utiliser **Musique dynamique** ou **Neutre**.

## 6. Choisir le format de sortie

![Fenêtre réelle de configuration de l'export](docs/screenshots/05-export.png)

| Besoin | Choix conseillé |
|---|---|
| Vidéo standard | Vidéo et audio → Automatique → 30 i/s → 8 Mbit/s |
| Vidéo sans son | Vidéo sans audio |
| Récupérer uniquement le son | Audio uniquement (M4A, Ogg ou WebM selon navigateur) |
| Travailler le son dans un autre logiciel | WAV PCM 16 bits, stéréo, 44,1 ou 48 kHz |

Les formats MP4/WebM et les codecs proposés dépendent du navigateur. Les résolutions vont de 360p à 2160p (petit côté), avec conservation du ratio. Les sorties agrandies sont mises à l'échelle, pas rendues en 4K native. Cadences et débits sont des valeurs cibles.

Sur ordinateur, le fichier est téléchargé. Sur Android, l'application utilise le dossier **Films/Clipix** ; vérifier le fichier dans le gestionnaire de fichiers.

## Raccourcis ordinateur

| Action | Raccourci |
|---|---|
| Lecture / pause | Espace |
| Couper | S |
| Supprimer | Suppr |
| Dupliquer | Ctrl+D |
| Annuler / rétablir | Ctrl+Z / Ctrl+Y |
| Avancer / reculer | Flèches droite / gauche |
| Zoom timeline | Ctrl + molette |

## État réel de cette version

- Montage de base, recadrage, ajout de musique et export : testés par l'utilisateur sur la version web initiale.
- Pro Studio : contrôles de calcul LUT, mixage neutre et WAV effectués ; captures réalisées sur la version HTML réellement publiée.
- Android Build 2 : APK reconstruit, signature V2/V3 et intégrité vérifiées par GitHub Actions. Test sur appareil physique encore nécessaire.
- Export vidéo en temps réel : garder l'onglet actif ; les performances dépendent du matériel.
- WAV hors ligne : 15 minutes maximum ; certains fichiers vidéo ne se décodent pas dans ce mode. Utiliser alors l'export audio en temps réel.
- Pas encore de sauvegarde complète de projet : exporter avant de fermer. Pas de multipiste vidéo superposée, tracking, détourage IA ou véritable moteur HDR/4K natif.
- Les modules FX sont intégrés ; il ne s'agit pas de plugins OFX/VST externes.

## Documentation et développement

[Documentation Pro Studio](https://github.com/asblPixels/CLIPIX/blob/release/android-pro-studio/PRO-STUDIO.md) · [Publication Android et SHA-256](https://github.com/asblPixels/CLIPIX/releases/tag/android-studio-test-2-51750e6) · [Construction Android automatisée](https://github.com/asblPixels/CLIPIX/actions/runs/49643815401)

Le fichier HTML Pro Studio est disponible sur la branche `release/android-pro-studio`. Le fichier historique à la racine de `main` peut correspondre à une version antérieure : utiliser les liens de téléchargement ci-dessus.

**Pixel's ASBL — Boussu, Belgique** · [asblpixels.be](https://asblpixels.be)

## Gouvernance du développement

[Cahier des charges](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/CAHIER-DES-CHARGES.md) · [Règles des agents](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/AGENTS.md) · [Registre des missions](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/governance/MISSIONS.json) · [Critères de publication](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/governance/RELEASE-GATE.md).

La branche de développement ajoute également un guide interactif en cinq étapes, des repères de cadrage, un contrôle avant export avec estimation de taille, des images clés multiples et une voix off locale (microphone navigateur compatible uniquement). Le guide, les repères, l'estimation et les images clés ont passé la suite Chromium. Le dialogue voix off a été testé, pas encore l'enregistrement micro réel. La copie de secours locale opt-in (100 Mio) a passé la recette Chromium. Nouveaux outils audio locaux : mesure de crête/RMS, normalisation de crête, détection et suppression réversible des silences audio, en validation. Les missions GitHub sont ouvertes mais ne signifient pas que des agents externes sont en cours d'exécution.

**Engagement CLIPIX :** sans publicité, sans compte obligatoire, sans filigrane imposé, sans abonnement nécessaire aux outils locaux. Les médias restent sur l'appareil par défaut.

## Fluidité du rendu — 16 décembre 2026

Le moteur compatible optimisé a réussi la [recette Chromium](https://github.com/asblPixels/CLIPIX/actions/runs/49745654372) : vidéo synthétique animée avec audio, 360p/30 FPS, 90 images encodées en 3 secondes, aucun intervalle supérieur à 67 ms. Traitement CPU d'étalonnage 720p : médiane 28,3 ms contre 55,2 ms auparavant, dans le même environnement de test. L'interface a été allégée et les poignées de montage/fondu et le copier-coller ont passé la recette.

La branche Creator Studio introduit également un mode précis hors ligne WebM, avec [Mediabunny](https://mediabunny.dev/) libre (MPL-2.0) embarqué localement dans le HTML généré. La nouvelle recette vérifie 60 images encodées en cadence fixe sur 2 secondes, la présence de mouvement et de l'audio. Le prochain APK de test est conditionné à cette recette. Limites initiales : 5 minutes, 1080p en sortie mise à l'échelle, codecs et WebCodecs selon appareil. Voir [le guide technique](https://github.com/asblPixels/CLIPIX/blob/feature/clipix-creator-ui/CREATOR-STUDIO.md). Les mesures sur téléphone physique restent à effectuer.
