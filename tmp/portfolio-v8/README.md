# Portfolio V8 — passation des planches E, F et G

> **Ne pas merger.** Cette branche sert seulement à transmettre la refonte graphique du portfolio à une autre session Claude Code. Le dossier `tmp/` est ignoré par git : ces fichiers ont été ajoutés de force.

## Contexte

Sylvain refait le design de sdeparte.com avec une ambiance « jeu vidéo ». Les propositions ont été construites dans un canevas Claude Design privé, page « V8 · Ambiance jeu vidéo ». Ce dossier en extrait les trois planches retenues :

| Planche | Contenu | Rendu |
|---|---|---|
| **E · Setup** | Scène du bureau : Sylvain assis, mains animées sur le clavier ; écran incurvé avec IDE, simulateurs Android (System Breach) et iOS (Ma Collec') et fenêtre Claude Code ; logos des technologies maîtrisées qui jaillissent de l'IDE et technologies d'IA qui jaillissent de Claude Code, en deux arcs de cercle. | `rendus/V8E-Setup.png` |
| **F · Tableau** | Tableau blanc à aimants « Mes réalisations » : 10 cartes de projets, filtres, Sylvain debout à côté. | `rendus/V8F-Tableau.png` |
| **G · Parcours** | Frise qui remonte le temps : Trixell (alternance), Licence pro, BTS IRIS, Bac STI. Chaque scène est animée : arcs électriques, LED, code qui défile sur les écrans, balayage du détecteur. | `rendus/V8G-Parcours.png` |

## Direction artistique (décidée le 2026-12-19)

- **Toutes les illustrations sont générées par Sylvain avec Gemini.** L'agent ne dessine pas : il écrit les prompts, puis détoure, nettoie, mesure, anime et met en page.
- **Style de référence : la scène du Bac STI** (`images/24b0be64ac22959ef95dcf946e2e43cc.png`). Illustration vectorielle plate et douce, **sans contours noirs**, ombrages en dégradés doux, fond violet.
- La direction « pixel art 16 bits » du 18 décembre est abandonnée.
- **Pas de pastilles de fenêtre Mac** (fermer, réduire, plein écran) sur les écrans dessinés.
- Respecter `prefers-reduced-motion` : toutes les animations s'arrêtent.

## Incohérences de style encore ouvertes

C'est ici qu'un outil vectoriel comme VectorCraft peut aider, là où le traitement d'image a échoué :

1. **Tableau blanc** (`images/f5ae4a4cacf730f7ca91aada1bbd1ba9.png`) : contours encrés, blanc pur et gris froid, contrairement au style du Bac. Le retrait automatique des contours a abîmé les aimants et le cadre (essai : `outils/sans-contour.js`).
2. **Personnage debout de 3/4** (`images/488bfb4383707fbffe59b0fcedd0cd13.png`) : plus plat et plus saturé que les scènes.
3. **Scène Trixell** (`images/3adff1fb30b116de77b255e0d82da2dc.png`) : contours sombres visibles autour du visage, de l'oreille et de la blouse.
4. **Âge au Bac** : le personnage a le même visage qu'adulte, alors qu'il avait 16 ans.

Si une image est redessinée, **les incrustations doivent être remesurées** : coins d'écran, positions des LED, masques. Voir « Méthodes ».

## Contenu du dossier

- `canevas/` : les trois planches au format Claude Design (`.dc.html`). Les images y sont référencées en `/_blob/<id>`. Pour les réimporter dans un canevas, envoyer chaque image comme asset puis remplacer les identifiants.
- `autonome/` : les mêmes planches, qui s'ouvrent dans un navigateur ordinaire. `dc-autonome.js` est un petit moteur qui remplace celui du canevas : il gère `{{valeur}}`, `<sc-for>`, `onClick` et `setState`. `images.js` redirige `/_blob/<id>` vers `../images/`. Les boutons (pose, filtre, cartes) fonctionnent. Les polices viennent de Google Fonts : il faut une connexion.
- `images/` : les 48 images utilisées, nommées par leur identifiant d'asset.
- `rendus/` : capture figée de chaque planche (1440 px de large).
- `outils/` : les scripts de mesure et de nettoyage. Leurs chemins pointent vers l'ancien espace de travail et sont à adapter. Ils utilisent Node, Python 3 et ImageMagick ; les `.js` chargent `codixel/core/pixel.js` (un skill local de lecture et d'écriture de pixels).

## Rôle des principales images

| Identifiant | Rôle |
|---|---|
| `1aec6a82…` | Setup sans chaise (planche E) ; `2474085b…` en est la version pixel |
| `61a292e0…`, `d44bc4f1…`, `c825703f…` | Pose assise découpée en 3 calques : corps, main éloignée, main proche (animées). Versions pixel : `a16eadd3…`, `db048149…`, `5ff21fb9…` |
| `5fdb8104…`, `0acde631…`, `c58d5885…` | Écrans réels de System Breach (simulateur Android) |
| `36550575…`, `b9c57f2c…`, `5f8e6d57…` | Écrans réels de Ma Collec' (simulateur iOS) |
| `26fc381b…`, `814aeebd…`, `915593a3…`, `aa5417bf…`, `f9089762…` | Logos MongoDB, Docker, GitLab, Go, Python (Simple Icons, CC0) ; les autres petits PNG sont les logos du site actuel (`public/imgs/`) |
| `f5ae4a4c…` | Tableau blanc ; `915ce041…`, `008ec55e…`, `36f7bb83…` sont les aimants rose, turquoise et violet |
| `488bfb43…` | Personnage debout de 3/4 (planche F, en miroir) |
| `24b0be64…` | Bac STI (référence de style) |
| `070ade63…` | BTS IRIS |
| `928d385a…` | Licence pro |
| `3adff1fb…` | Trixell ; `58713333…` est le masque de la plaque du détecteur |
| JPG `2147234f…`, `a514618a…`, etc. | Vignettes des projets, reprises de `public/realisations/` |

## Méthodes qui ont fait leurs preuves

- **Écran en perspective** : mesurer les 4 coins, puis projeter un rectangle dessus avec une homographie convertie en `matrix3d` CSS (fonction `m3d` dans `outils/incrustations-parcours.py`). Pour mesurer, remplir la dalle depuis son centre selon sa couleur, ajuster une droite sur chaque bord et prendre les intersections (`outils/ecran2.js`, `outils/bas.js`). Toujours contrôler le contour sur un zoom ×3 : des coins relevés à l'œil étaient faux de 6 à 7 px.
- **Écran incurvé** (planche E) : le découper en 3 segments, chacun projeté sur ses propres coins (`outils/ecran-incurve-setup.py`).
- **LED** : détecter les taches de couleur de 2 à 30 px (`outils/leds.js`), puis vérifier en les forçant en rouge sur un zoom ×4.
- **Effet qui reste sur une surface et passe sous la main** : masque calculé depuis les pixels, appliqué en CSS `mask-image` (`outils/m3.js`).
- **Liserés cyan ou verts autour d'un détourage** : recolorer depuis les pixels voisins au lieu d'effacer, en restreignant à la zone du personnage (`outils/f3.js`, `f4.js`, `fusion.js`).
- **Jets de technologies** : vrais arcs de cercle échantillonnés en variables CSS `--x1…--y8`, décalés par des `animation-delay` négatifs.
- **Toujours vérifier sur un rendu** (Chrome headless `--screenshot`) avant de livrer. Les animations y sont figées : forcer l'état visible en CSS pour contrôler une position.

## Ce qui reste à faire

- Corriger les 4 incohérences de style ci-dessus.
- Scènes de parcours après 2012 : AUSY, Alprobotic, ProwebCE, auto-entreprise, puis la suite. Dates et intitulés à confirmer avec Sylvain.
- Les descriptions courtes sous les scènes et sous System Breach ont été écrites par l'agent : elles sont à faire valider.
- Intégrer le résultat dans le site Symfony (Twig + Webpack Encore).
