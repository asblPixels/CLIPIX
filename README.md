# Clipix — montage vidéo dans le navigateur

Éditeur vidéo léger de **Pixel's ASBL** (Boussu). Une seule page HTML, aucun serveur,
aucune installation, aucun compte : les fichiers ne quittent jamais l'ordinateur.

## Lancer (Fedora)

```bash
# Ouvrir directement
xdg-open index.html            # ou : firefox index.html / chromium-browser index.html

# Ou via un mini-serveur local (conseillé pour les partager sur le réseau de l'atelier)
python3 -m http.server 8080    # puis http://localhost:8080
```

Navigateur conseillé : **Chromium / Chrome** (`sudo dnf install chromium`) — l'export y sort en MP4.
Firefox fonctionne aussi (export en WebM).

## Fonctionnalités

| Zone | Ce qu'on peut faire |
|---|---|
| Médias | Import vidéos, images, sons (bouton ou glisser-déposer), vignettes |
| Timeline | 3 pistes (Texte / Vidéo / Audio), glisser pour réordonner, poignées pour raccourcir, zoom (curseur ou Ctrl+molette) |
| Édition | Couper à la tête de lecture (S), supprimer, dupliquer, annuler/rétablir (100 étapes) |
| Clip | Vitesse 0,25×–4×, volume, muet, cadrage ajuster/remplir, zoom, effet Ken Burns |
| Filtres | 8 préréglages + réglages fins (luminosité, contraste, saturation, teinte, sépia, flou) |
| Transitions | Fondu noir, fondu enchaîné, glissement, zoom |
| Texte | 5 styles prêts, police, taille, couleur, contour, fond, lueur, animations (fondu, pop, monter, machine à écrire), déplacement à la souris dans l'aperçu |
| Audio | Musique de fond, volume, fondus d'entrée/sortie, caler sur la durée de la vidéo |
| Format | 9:16, 16:9, 1:1, 4:5, couleur de fond |
| Export | MP4 (Chrome) ou WebM (Firefox), avec le son |

## Raccourcis
Espace lecture/pause · S couper · Suppr supprimer · Ctrl+D dupliquer · Ctrl+Z / Ctrl+Y · ← → image par image

## Limites connues / à faire
- L'export se fait **en temps réel** (une vidéo de 1 min prend 1 min) — ne pas changer d'onglet pendant l'export.
- Pas encore : sauvegarde du projet, sous-titres automatiques, détourage, autocollants, keyframes, plusieurs pistes vidéo superposées (incrustation), voix off au micro, modèles.
- Pour des projets lourds : Kdenlive (`flatpak install flathub org.kde.kdenlive`) ou Shotcut (`flatpak install flathub org.shotcut.Shotcut`).

## Version Android (Clipix.apk)

- Android 8.0 ou plus récent. Copier `Clipix.apk` sur le téléphone, l'ouvrir et autoriser « Installer des applis inconnues ».
- Fonctionne **hors ligne**, sans permission Internet. Les vidéos exportées vont dans **Films/Clipix** (visibles dans la galerie).
- Bouton ⚙ dans la barre de la timeline : ouvre les réglages de l'élément sélectionné. Retour deux fois pour quitter.
- Signée avec une clé de **débogage** : suffisant pour installer et partager en direct, pas pour le Play Store.

### Recompiler l'APK (Fedora, sans Android Studio)

```bash
sudo dnf install java-21-openjdk-devel zip unzip
mkdir -p android/tools && cd android/tools
curl -LO https://github.com/iBotPeaches/Apktool/releases/download/v3.0.3/apktool_3.0.3.jar && mv apktool_3.0.3.jar apktool.jar
curl -L -o signer.jar https://github.com/patrickfav/uber-apk-signer/releases/download/v1.3.0/uber-apk-signer-1.3.0.jar
curl -L -o dx.jar https://repo1.maven.org/maven2/com/jakewharton/android/repackaged/dalvik-dx/11.0.0_r3/dalvik-dx-11.0.0_r3.jar
curl -L -o android-all.jar https://repo1.maven.org/maven2/org/robolectric/android-all/14-robolectric-10818077/android-all-14-robolectric-10818077.jar
cd .. && ./build.sh                       # → ../Clipix.apk
```

Pour une version Play Store : créer une clé (`keytool -genkeypair -v -keystore clipix.jks -alias clipix -keyalg RSA -keysize 4096 -validity 10000`)
puis `KS=clipix.jks KS_ALIAS=clipix ./build.sh`. **Garder ce fichier .jks précieusement** : sans lui, plus de mise à jour possible.
