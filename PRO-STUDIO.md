# CLIPIX Pro Studio — version web expérimentale

Pixel's ASBL. Page HTML autonome, sans dépendance distante, basée sur la branche FX Studio. APK et versions précédentes conservés.

## Édition
- Points d'entrée/sortie précis, position X/Y, rotation, miroir, zoom.
- Animation entre le cadrage initial et final, interpolation linéaire ou douce (pas de timeline de keyframes multiples).
- Détachement audio à vitesse 1×, fondus audio sur clips vidéo.

## FX
20 modules visuels, 14 presets combinés, 18 filtres couleur, 10 transitions actives. Les cinq nouveaux effets sont halation rouge (approximation par diffusion teintée), focus doux, poussière pellicule, braises, double ton créatif. Quatre nouveaux presets : Pellicule 35 mm, Portrait glamour, Épopée de feu, Clip électro.

## Couleur
Dix looks créatifs, exposition, température, tint, lift, gamma, gain, contraste, saturation, histogramme RGB échantillonné. Import LUT 3D .cube de taille 2–65, domaine configurable, interpolation trilinéaire, intensité de LUT. Traitement RGB 8 bits avec table intermédiaire 33³ ; ce n'est pas un moteur HDR/log/ACES ni un étalonnage colorimétrique certifié. La LUT reste en mémoire pour la session. Les presets JSON de FX Studio ne sauvegardent pas encore le nouvel étalonnage et les LUT.

## Mixage
Égaliseur trois bandes, coupe-bas, panoramique, compresseur, gain de sortie, sept presets (dont neutre), indicateur de crête du mix. Les réglages neutres utilisent une voie sèche. Pas de réduction de bruit IA ni d'analyse LUFS. Traitement par média.

## Export
- Vidéo avec/sans audio, audio seul, WAV PCM 16 bits stéréo 44,1/48 kHz.
- MP4, WebM, M4A, Ogg audio selon capacités MediaRecorder réellement déclarées par le navigateur.
- Résolution originale ou 360/720/1080/1440/2160 sur le petit côté ; rapport du projet conservé. Les sorties agrandies sont mises à l'échelle, non rendues nativement en 4K.
- 24/25/30/50/60 images/s cibles, 2–50 Mbit/s vidéo, 96–320 kbit/s audio cibles. Le navigateur choisit l'encodage effectif.
- WAV hors ligne : limite 15 minutes, certains conteneurs vidéo ne sont pas décodables par decodeAudioData. La modification de vitesse peut changer la hauteur en WAV ; les fondus enchaînés peuvent différer du temps réel. En cas d'échec, utiliser audio seul temps réel.
- Export vidéo temps réel, conserver l'onglet actif.

## Vérification réalisée
- Compilation syntaxique JavaScript après chaque modification.
- LUT identité, étalonnage neutre, monochrome et rejet de LUT incomplète.
- Mixage sur nœuds simulés : bypass neutre, preset voix, réinitialisation.
- En-tête WAV stéréo 48 kHz et échantillons PCM vérifiés.
- Dimensions portrait natives, 1080 et 2160 vérifiées.
- Aucun test de rendu ou d'encodage sur un navigateur réel dans cette session.

## Recette avant fusion
Tester d'abord un montage sans traitement ; puis les FX seuls, une LUT identité, une LUT créative, un look couleur, la rotation et l'animation, les points de montage, le détachement audio, le compresseur et l'égaliseur. Vérifier la lecture et les fichiers exportés MP4, vidéo muette, audio seul et WAV dans un lecteur externe. Tester annulation d'export et annuler/rétablir. Mesurer la fluidité de l'étalonnage CPU sur la machine cible. Aucune parité DaVinci Resolve revendiquée.
