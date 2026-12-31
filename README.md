<pre>
===============================================================================
                                Chasse à l’ogre
                          Documentation du jeu vidéo
                            Version 1 créée en 2026
===============================================================================

<span id="Table des matières">Table des matières</span>
------------------

  <a href="#1">1. À propos</a>
  <a href="#2">2. Installation</a>
    <a href="#2.1">2.1. Préambule</a>
    <a href="#2.2">2.2. Pour jouer</a>
    <a href="#2.3">2.3. Pour développer</a>
  <a href="#3">3. Fonctionnement</a>
    <a href="#3.1">3.1. Synopsis</a>
    <a href="#3.2">3.2. Fenêtre</a>
    <a href="#3.3">3.3. Interface</a>
    <a href="#3.4">3.4. Règles</a>
  <a href="#4">4. Instructions</a>
    <a href="#4.1">4.1. Chargement</a>
    <a href="#4.2">4.2. Menu</a>
    <a href="#4.3">4.3. Session</a>
    <a href="#4.4">4.4. Pause</a>
    <a href="#4.5">4.5. Fin</a>
  <a href="#5">5. Licences et attributions</a>
    <a href="#5.1">5.1. Code source et scripts</a>
    <a href="#5.2">5.2. Ressources</a>
    <a href="#5.3">5.3. Fichier exécutable</a>
    <a href="#5.4">5.4. Annexes et présent document</a>
  <a href="#6">6. Informations utiles</a>

  <span id="1"><a href="#Table des matières">1. À propos</a></span>
  ===========

« Chasse à l’ogre » est un :
– jeu vidéo de réflexe ;
– programme développé en Python avec pygame-ce pour Windows.

  <span id="2"><a href="#Table des matières">2. Installation</a></span>
  ===============

    <span id="2.1"><a href="#Table des matières">2.1. Préambule</a></span>
    --------------

Récupérez sur votre ordinateur le dossier :
– par téléchargement puis décompression de l’archive à l’adresse
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/archive/refs/tags/v1.zip">&lt;https://github.com/pierre-halipre/chasse-a-l-ogre-python/archive/refs/tags/</a>
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/archive/refs/tags/v1.zip">v1.zip&gt;</a> ;
– nommé « chasse-a-l-ogre-python-1 » ;
– à ouvrir pour accéder aux fichiers :
  – d’image,
  – de licences et d’attributions ;
– contenant les dossiers suivants :
  – « src » avec le code source,
  – « scripts » avec les scripts,
  – « res » avec les ressources,
  – « docs » avec les annexes du présent document.

    <span id="2.2"><a href="#Table des matières">2.2. Pour jouer</a></span>
    ---------------

Récupérez sur votre ordinateur le fichier exécutable :
– par téléchargement à l’adresse
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/v1/chasse_a_l_ogre.exe">&lt;https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/</a>
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/v1/chasse_a_l_ogre.exe">v1/chasse_a_l_ogre.exe&gt;</a> ;
– nommé « chasse_a_l_ogre.exe » ;
– à exécuter pour jouer au jeu vidéo ;
– pouvant d’abord être signalé à l’exécution comme programme non reconnu :
  – par le système d’exploitation,
  – avec la possibilité de confirmer l’exécution.

La configuration indicative est la suivante :
– le système d’exploitation Windows 10 64 bits ou ultérieur ;
– un processeur x64 de 2 GHz au minimum ;
– une mémoire vive disponible de 186 Mo au minimum ;
– un espace disque disponible de 55 Mo au minimum réparti comme suit :
  – 19 Mo pour le téléchargement,
  – 36 Mo dans le dossier temporaire pour l’exécution ;
– une définition d’écran de 800 pixels par 600 pixels au minimum ;
– des haut-parleurs ou un casque facultatifs pour les sons ;
– une souris ou un pavé tactile obligatoire ;
– les bibliothèques Microsoft Visual C++ v14 Redistributable 14.51.36247.0 :
  – ou ultérieures,
  – par installation après téléchargement à l’adresse
    <a href="https://aka.ms/vs/18/release/14.51.36247/VC_Redist.x64.exe">&lt;https://aka.ms/vs/18/release/14.51.36247/VC_Redist.x64.exe&gt;</a>.

    <span id="2.3"><a href="#Table des matières">2.3. Pour développer</a></span>
    --------------------

Les prérequis sont les suivants :
– le système d’exploitation Windows 10 64 bits ou ultérieur ;
– l’installation de Python 3.15.0 :
  – par téléchargement à l’adresse
    <a href="https://www.python.org/downloads/release/python-3150/">&lt;https://www.python.org/downloads/release/python-3150/&gt;</a>,
  – via le fichier correspondant à l’installateur Windows,
  – compatible avec l’architecture de votre ordinateur,
  – avec l’ajout de Python à la variable d’environnement « PATH » ;
– une connexion à l’internet pour l’installation de l’environnement virtuel.

Le dossier « src » contient :
– le module Python « main.py » comme point d’entrée du programme ;
– les modules Python utilisés par « main.py ».

Le dossier « scripts » contient les fichiers de commandes suivants :
– « install.bat » pour installer l’environnement virtuel ;
– à utiliser après l’installation de l’environnement virtuel :
  – « open.bat » pour ouvrir l’environnement de développement intégré IDLE,
  – « lint.bat » pour analyser le code source,
  – « run.bat » pour exécuter le programme,
  – « build.bat » pour construire le fichier exécutable ;
– « clean.bat » pour supprimer le cas échéant :
  – l’environnement virtuel,
  – les éléments créés lors de la construction du fichier exécutable.

Les fichiers de commandes s’exécutent :
– dans une invite de commandes à ouvrir dans le dossier « scripts » ;
– par saisie de leur nom de fichier ;
– en affichant dans l’invite de commandes ouverte :
  – les opérations réalisées,
  – l’emplacement des éléments éventuellement créés.

Les principaux éléments de l’environnement virtuel sont les suivants :
– la bibliothèque pygame-ce 2.5.8 ;
– les outils :
  – pycodestyle 2.15.0,
  – Pylint 4.1.3,
  – PyInstaller 6.22.3.

  <span id="3"><a href="#Table des matières">3. Fonctionnement</a></span>
  =================

    <span id="3.1"><a href="#Table des matières">3.1. Synopsis</a></span>
    -------------

Un magicien se retrouve au cœur d’un royaume.
En avant pour une chasse à l’ogre !
En effet, de méchants monstres arrivent de toutes parts.
À l’attaque pour leur lancer des sorts au plus vite !
Cependant, de gentils humains se promènent un peu partout.
Gare à ne pas leur lancer des sorts par erreur !
Le magicien saisit sa baguette magique pour faire apparaître une barricade.
À vous de lui faire lancer des sorts maintenant !

<img src="./docs/SCREENSHOT_readme_3_1.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_3_1.png ».)"/>

    <span id="3.2"><a href="#Table des matières">3.2. Fenêtre</a></span>
    ------------

Le programme :
– s’ouvre dans une fenêtre :
  – au milieu de l’écran,
  – non redimensionnable,
  – avec une barre de titre pouvant réduire la fenêtre et fermer le programme,
  – avec des bordures ;
– commence par le chargement.

L’intérieur de la fenêtre :
– exclut la barre de titre et les bordures ;
– occupe les trois quarts de la hauteur de l’écran ;
– a un rapport largeur sur hauteur d’environ huit onzièmes.

    <span id="3.3"><a href="#Table des matières">3.3. Interface</a></span>
    --------------

L’interface :
– est affichée à l’intérieur de la fenêtre après le chargement ;
– est composée de :
  – deux boutons placés à l’horizontale en haut de l’intérieur de la fenêtre,
  – la zone de la partie sur le reste de l’intérieur de la fenêtre ;
– a des éléments cliquables avec un :
  – clic gauche de la souris,
  – appui sur le pavé tactile ;
– possède les statuts suivants :
  – menu correspondant à une partie jouée automatiquement,
  – session correspondant à la partie en cours,
  – pause correspondant à la partie suspendue,
  – fin correspondant à la partie terminée ;
– conserve le même agencement durant tous les statuts.

La zone de la partie :
– représente le royaume ;
– est composée d’un espace central et de six espaces limitrophes :
  – délimités visuellement,
  – placés en cercle autour de l’espace central,
  – cliquables seulement durant la partie en cours ;
– peut selon le statut :
  – être grisée,
  – avoir des textes affichés dessus.

Les boutons :
– sont cliquables ;
– proposent des actions différentes selon le statut.

Le bouton de gauche émet lors d’un clic dessus un bruitage :
– seulement durant la partie en cours et la pause ;
– différent selon le statut.

    <span id="3.4"><a href="#Table des matières">3.4. Règles</a></span>
    -----------

Les monstres et les humains :
– forment des groupes de trois individus identiques ;
– se distinguent par leur couleur respectivement verte et blanche ;
– apparaissent à répétition sur la zone de la partie comme suit :
  – arrivée sur l’un des espaces limitrophes inoccupés,
  – attente sur l’espace limitrophe durant un moment,
  – sortie de l’espace limitrophe ;
– disparaissent ensemble :
  – soit en recevant un seul sort du magicien,
  – soit à leur sortie ;
– avec le temps écoulé de la partie :
  – se déplacent de plus en plus vite,
  – apparaissent de moins en moins longtemps,
  – sont de plus en plus présents simultanément ;
– émettent un bruitage :
  – seulement durant la partie en cours,
  – à leur arrivée et en recevant un seul sort du magicien,
  – différent selon la circonstance et selon les monstres et les humains.

Le magicien :
– occupe toujours l’espace central ;
– fait initialement apparaître une barricade sur l’espace central ;
– lance des sorts sur les monstres et les humains :
  – après un clic sur leur espace limitrophe,
  – à partir de leur arrivée et jusqu’à leur sortie ;
– fait disparaître la barricade une fois trop basse ;
– émet un bruitage :
  – seulement durant la partie en cours,
  – à l’apparition et à la disparition de la barricade,
  – différent selon la circonstance.

Concernant le déroulement :
– la marque :
  – est initialement de zéro point,
  – n’est affichée qu’une fois la partie terminée ;
– chaque disparition des monstres et des humains augmente la marque :
  – en fonction de la durée écoulée depuis leur arrivée,
  – avec un gain de points décroissant pour les monstres,
  – avec un gain de points croissant pour les humains ;
– un clic sur un espace limitrophe ne permettant pas de faire lancer un sort :
  – n’a pas d’effet,
  – n’est pas mis en attente ;
– l’objectif est :
  – de faire lancer des sorts sur les monstres le plus vite possible,
  – d’éviter de faire lancer des sorts sur les humains autant que possible ;
– la performance :
  – représente le pourcentage de réussite de l’objectif,
  – est initialement de cent pour cent,
  – prolonge proportionnellement le temps restant de la partie ;
– la barricade :
  – sert d’indicateur du temps restant de la partie,
  – s’abaisse progressivement et en fonction de la performance,
  – une fois disparue termine la partie ;
– le temps d’une partie est d’environ une minute pour une performance moyenne.

  <span id="4"><a href="#Table des matières">4. Instructions</a></span>
  ===============

    <span id="4.1"><a href="#Table des matières">4.1. Chargement</a></span>
    ---------------

À l’intérieur de la fenêtre :
– le nom du jeu vidéo est affiché en haut ;
– l’icône du jeu vidéo est affichée au milieu ;
– la mention de droit d’auteur du jeu vidéo est affichée en bas.

<img src="./docs/SCREENSHOT_readme_4_1.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_1.png ».)"/>

Patientez :
– quelques secondes ;
– jusqu’à l’affichage du menu à l’intérieur de la fenêtre.

    <span id="4.2"><a href="#Table des matières">4.2. Menu</a></span>
    ---------

Durant l’affichage du menu :
– la zone de la partie est grisée ;
– « CHASSE À L’OGRE » est affiché au milieu de la zone de la partie ;
– une partie est jouée automatiquement en arrière-plan comme démonstration ;
– la musique est lancée.

<img src="./docs/SCREENSHOT_readme_4_2.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_2.png ».)"/>

Cliquez sur le bouton de :
– gauche pour commencer une nouvelle partie ;
– droite pour fermer le programme.

    <span id="4.3"><a href="#Table des matières">4.3. Session</a></span>
    ------------

Durant l’affichage de la session :
– la zone de la partie n’est pas grisée ;
– le temps de la partie s’écoule ;
– la partie est en cours ;
– la musique est coupée.

<img src="./docs/SCREENSHOT_readme_4_3.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_3.png ».)"/>

Cliquez sur :
– un espace limitrophe pour tenter de faire lancer un sort ;
– le bouton de :
  – gauche pour suspendre la partie,
  – droite pour arrêter la partie et aller au menu.

    <span id="4.4"><a href="#Table des matières">4.4. Pause</a></span>
    ----------

Durant l’affichage de la pause :
– la zone de la partie est grisée ;
– « PARTIE EN PAUSE » est affiché en haut de la zone de la partie ;
– le temps écoulé de la partie est affiché en bas de la zone de la partie ;
– le temps de la partie ne s’écoule pas ;
– la partie est suspendue ;
– la musique est coupée.

<img src="./docs/SCREENSHOT_readme_4_4.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_4.png ».)"/>

Cliquez sur le bouton de :
– gauche pour reprendre la partie ;
– droite pour arrêter la partie et aller au menu.

    <span id="4.5"><a href="#Table des matières">4.5. Fin</a></span>
    --------

Durant l’affichage de la fin :
– la zone de la partie est grisée ;
– « PARTIE TERMINÉE » est affiché en haut de la zone de la partie ;
– la marque de la partie est affichée en bas de la zone de la partie ;
– le temps de la partie ne s’écoule pas ;
– la partie est terminée ;
– la musique est coupée.

<img src="./docs/SCREENSHOT_readme_4_5.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_5.png ».)"/>

Cliquez sur le bouton de :
– gauche pour commencer une nouvelle partie ;
– droite pour aller au menu.

  <span id="5"><a href="#Table des matières">5. Licences et attributions</a></span>
  ===========================

    <span id="5.1"><a href="#Table des matières">5.1. Code source et scripts</a></span>
    ---------------------------

Les fichiers suivants sont distribués sous licence GPL-3.0-or-later :
– modules Python du code source ;
– fichiers de commandes des scripts.

    <span id="5.2"><a href="#Table des matières">5.2. Ressources</a></span>
    ---------------

Le dossier « res » contient des ressources qualifiées :
– soit de dérivées ;
– soit d’originales.

Les ressources dérivées :
– ont pour origine des ressources tierces réparties en :
  – images,
  – sons ;
– correspondent à des ressources tierces :
  – provenant d’une ou de plusieurs origines,
  – conservant chacune ses conditions de licence ;
– sont distribuées chacune selon les conditions de licence de :
  – soit son origine,
  – soit chacune de ses origines.

Les origines des images dérivées sont les suivantes :
– « UI Pack - Adventure » par Kenney (Kenney) à l’adresse
  <a href="https://opengameart.org/content/ui-pack-adventure">&lt;https://opengameart.org/content/ui-pack-adventure&gt;</a> sous licence CC0-1.0
  pour :
  – « frame_0.png » en 2026 après découpage et réorganisation,
  – « panel_0.png » en 2026 après découpage et réorganisation ;
– « Game icons » par Kenney (Kenney) à l’adresse
  <a href="https://opengameart.org/content/game-icons">&lt;https://opengameart.org/content/game-icons&gt;</a> sous licence CC0-1.0 pour :
  – « buttons_0.png » en 2026 après découpage et réorganisation et coloriage ;
– « Boxy Bold Font Split » par Cem Kalyoncu (cemkalyoncu) et Clint Bellanger à
  l’adresse <a href="https://opengameart.org/content/boxy-bold-font-split">&lt;https://opengameart.org/content/boxy-bold-font-split&gt;</a> sous licence
  CC0-1.0 pour :
  – « font_0.png » en 2026 après découpage et réorganisation et coloriage ;
– « 16x16 Puny World Tileset » par Shade à l’adresse
  <a href="https://opengameart.org/content/16x16-puny-world-tileset">&lt;https://opengameart.org/content/16x16-puny-world-tileset&gt;</a> sous licence
  CC0-1.0 pour :
  – « kingdom_0.png » en 2026 après découpage et réorganisation,
  – « loading_background.png » en 2026 après découpage ;
– « 16x16 Puny Dungeon Tileset » par Shade à l’adresse
  <a href="https://opengameart.org/content/16x16-puny-dungeon-tileset">&lt;https://opengameart.org/content/16x16-puny-dungeon-tileset&gt;</a> sous licence
  CC0-1.0 pour :
  – « kingdom_0.png » en 2026 après découpage et réorganisation,
  – « barricade_0.png » en 2026 après découpage et réorganisation,
  – « spell_0.png » en 2026 après découpage et réorganisation ;
– « Puny Characters » par Shade à l’adresse
  <a href="https://opengameart.org/content/puny-characters">&lt;https://opengameart.org/content/puny-characters&gt;</a> sous licence CC0-1.0 pour :
  – « wizard_0.png » en 2026 après découpage et réorganisation,
  – « monster_0_0.png » en 2026 après découpage et réorganisation,
  – « monster_0_1.png » en 2026 après découpage et réorganisation,
  – « monster_0_2.png » en 2026 après découpage et réorganisation,
  – « monster_0_3.png » en 2026 après découpage et réorganisation,
  – « human_0_0.png » en 2026 après découpage et réorganisation,
  – « human_0_1.png » en 2026 après découpage et réorganisation,
  – « caption_0.png » en 2026 après découpage,
  – « loading_foreground.png » en 2026 après découpage,
  – « icon.ico » en 2026 après découpage et redimensionnement et conversion ;
– « RPG Asset Pack » par Joke (BilouMaster) à l’adresse
  <a href="https://opengameart.org/content/rpg-asset-pack">&lt;https://opengameart.org/content/rpg-asset-pack&gt;</a> sous licence CC-BY-4.0
  pour :
  – « frame_1.png » en 2026 après découpage et réorganisation,
  – « kingdom_1.png » en 2026 après découpage et réorganisation,
  – « human_1_0.png » en 2026 après découpage et réorganisation,
  – « human_1_1.png » en 2026 après découpage et réorganisation ;
– « CC0 Book Icons » par Jordan Irwin (AntumDeluge) à l’adresse
  <a href="https://opengameart.org/content/cc0-book-icons">&lt;https://opengameart.org/content/cc0-book-icons&gt;</a> sous licence CC0-1.0 pour :
  – « panel_1.png » en 2026 après découpage ;
– « box symbols » par mold à l’adresse
  <a href="https://opengameart.org/content/box-symbols">&lt;https://opengameart.org/content/box-symbols&gt;</a> sous licence CC0-1.0 pour :
  – « buttons_1.png » en 2026 après découpage et réorganisation et coloriage ;
– « Good Neighbors pixel font » par Clint Bellanger à l’adresse
  <a href="https://opengameart.org/content/good-neighbors-pixel-font">&lt;https://opengameart.org/content/good-neighbors-pixel-font&gt;</a> sous licence
  CC0-1.0 pour :
  – « font_1.png » en 2026 après découpage et réorganisation ;
– « fantastic fence 16x16 » par InThePixel à l’adresse
  <a href="https://opengameart.org/content/fantastic-fence-16x16">&lt;https://opengameart.org/content/fantastic-fence-16x16&gt;</a> sous licence CC0-1.0
  pour :
  – « barricade_1.png » en 2026 après découpage et réorganisation ;
– « 16x16 Simple Fantasy RPG FX » par Emcee Flesher à l’adresse
  <a href="https://opengameart.org/content/16x16-simple-fantasy-rpg-fx">&lt;https://opengameart.org/content/16x16-simple-fantasy-rpg-fx&gt;</a> sous licence
  CC0-1.0 pour :
  – « spell_1.png » en 2026 après découpage et réorganisation ;
– « 16x16 Chibi RPG characters with weapons and shields » par Emcee Flesher et
  Joke (BilouMaster) à l’adresse
  <a href="https://opengameart.org/content/16x16-chibi-rpg-characters-with-weapons-and-shields">&lt;https://opengameart.org/content/</a>
  <a href="https://opengameart.org/content/16x16-chibi-rpg-characters-with-weapons-and-shields">16x16-chibi-rpg-characters-with-weapons-and-shields&gt;</a> sous licence CC-BY-4.0
  pour :
  – « wizard_1.png » en 2026 après découpage et réorganisation,
  – « monster_1_0.png » en 2026 après découpage et réorganisation,
  – « monster_1_1.png » en 2026 après découpage et réorganisation,
  – « monster_1_2.png » en 2026 après découpage et réorganisation,
  – « monster_1_3.png » en 2026 après découpage et réorganisation,
  – « caption_1.png » en 2026 après découpage ;
– « 64 16x16 food sprites » par Chris Sakkas (Sanglorian) et Henry Software à
  l’adresse <a href="https://opengameart.org/content/64-16x16-food-sprites">&lt;https://opengameart.org/content/64-16x16-food-sprites&gt;</a> sous
  licence CC0-1.0 pour :
  – « monster_1_0.png » en 2026 après découpage et réorganisation,
  – « monster_1_1.png » en 2026 après découpage et réorganisation,
  – « monster_1_2.png » en 2026 après découpage et réorganisation,
  – « monster_1_3.png » en 2026 après découpage et réorganisation ;
– « Free Game GUI » par pzUH à l’adresse
  <a href="https://opengameart.org/content/free-game-gui">&lt;https://opengameart.org/content/free-game-gui&gt;</a> sous licence CC0-1.0 pour :
  – « frame_2.png » en 2026 après découpage et réorganisation,
  – « panel_2.png » en 2026 après découpage et réorganisation,
  – « buttons_2.png » en 2026 après découpage et réorganisation ;
– « Pixel art outlined text fonts » par Vircon32 (Carra) à l’adresse
  <a href="https://opengameart.org/content/pixel-art-outlined-text-fonts">&lt;https://opengameart.org/content/pixel-art-outlined-text-fonts&gt;</a> sous licence
  CC-BY-4.0 pour :
  – « font_2.png » en 2026 après découpage et réorganisation ;
– « Adventure Awaits Asset Pack 1.0 » par IshtartPixels à l’adresse
  <a href="https://opengameart.org/content/adventure-awaits-asset-pack-10">&lt;https://opengameart.org/content/adventure-awaits-asset-pack-10&gt;</a> sous licence
  CC0-1.0 pour :
  – « kingdom_2.png » en 2026 après découpage et réorganisation,
  – « barricade_2.png » en 2026 après découpage et réorganisation ;
– « Mini Fantasy Sprites » par GrafxKid à l’adresse
  <a href="https://opengameart.org/content/mini-fantasy-sprites">&lt;https://opengameart.org/content/mini-fantasy-sprites&gt;</a> sous licence CC0-1.0
  pour :
  – « spell_2.png » en 2026 après découpage et réorganisation,
  – « wizard_2.png » en 2026 après découpage et réorganisation ;
– « Various Creatures » par GrafxKid à l’adresse
  <a href="https://opengameart.org/content/various-creatures">&lt;https://opengameart.org/content/various-creatures&gt;</a> sous licence CC0-1.0
  pour :
  – « monster_2_0.png » en 2026 après découpage et réorganisation,
  – « monster_2_1.png » en 2026 après découpage et réorganisation,
  – « monster_2_2.png » en 2026 après découpage et réorganisation,
  – « monster_2_3.png » en 2026 après découpage et réorganisation,
  – « human_2_0.png » en 2026 après découpage et réorganisation,
  – « human_2_1.png » en 2026 après découpage et réorganisation,
  – « caption_2.png » en 2026 après découpage.

Les origines des sons dérivés sont les suivantes :
– « Overworld Select - 8-bit Gameboy Track » par Ted Kerr (Wolfgang_) à
  l’adresse
  <a href="https://opengameart.org/content/overworld-select-8-bit-gameboy-track">&lt;https://opengameart.org/content/overworld-select-8-bit-gameboy-track&gt;</a> sous
  licence CC-BY-4.0 pour :
  – « theme_0.mp3 » en 2026 après raccourcissement et conversion ;
– « NES 8-bit sound effects » par Alex Semenov (shiru8bit) à l’adresse
  <a href="https://opengameart.org/content/nes-8-bit-sound-effects">&lt;https://opengameart.org/content/nes-8-bit-sound-effects&gt;</a> sous licence
  CC0-1.0 pour :
  – « wizard_come_0.mp3 » en 2026 après raccourcissement et conversion,
  – « wizard_leave_0.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_come_0.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_fall_0.mp3 » en 2026 après raccourcissement et conversion,
  – « human_come_0.mp3 » en 2026 après raccourcissement et conversion,
  – « human_fall_0.mp3 » en 2026 après raccourcissement et conversion ;
– « ZX Spectrum beeper sound effects » par Alex Semenov (shiru8bit) à l’adresse
  <a href="https://opengameart.org/content/zx-spectrum-beeper-sound-effects">&lt;https://opengameart.org/content/zx-spectrum-beeper-sound-effects&gt;</a> sous
  licence CC0-1.0 pour :
  – « buttons_pause_0.mp3 » en 2026 après raccourcissement et conversion,
  – « buttons_resume_0.mp3 » en 2026 après raccourcissement et conversion ;
– « 8-bit Haunted House Theme » par Wolfgang_ à l’adresse
  <a href="https://opengameart.org/content/8-bit-haunted-house-theme">&lt;https://opengameart.org/content/8-bit-haunted-house-theme&gt;</a> sous licence
  CC0-1.0 pour :
  – « theme_1.mp3 » en 2026 après raccourcissement et conversion ;
– « NES Sounds » par Sebastian Riedel (Basxto) à l’adresse
  <a href="https://opengameart.org/content/nes-sounds">&lt;https://opengameart.org/content/nes-sounds&gt;</a> sous licence CC0-1.0 pour :
  – « wizard_come_1.mp3 » en 2026 après raccourcissement et conversion,
  – « wizard_leave_1.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_come_1.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_fall_1.mp3 » en 2026 après raccourcissement et conversion,
  – « human_come_1.mp3 » en 2026 après raccourcissement et conversion,
  – « human_fall_1.mp3 » en 2026 après raccourcissement et conversion ;
– « Dog-O SFX » par Nooskewl 2020-2024 (troutsneeze) à l’adresse
  <a href="https://opengameart.org/content/dog-o-sfx">&lt;https://opengameart.org/content/dog-o-sfx&gt;</a> sous licence CC0-1.0 pour :
  – « buttons_pause_1.mp3 » en 2026 après raccourcissement et conversion,
  – « buttons_resume_1.mp3 » en 2026 après raccourcissement et conversion ;
– « Bonus Round - 8bit » par Wolfgang_ à l’adresse
  <a href="https://opengameart.org/content/bonus-round-8bit">&lt;https://opengameart.org/content/bonus-round-8bit&gt;</a> sous licence CC0-1.0
  pour :
  – « theme_2.mp3 » en 2026 après raccourcissement et conversion ;
– « 80 CC0 creature SFX » par rubberduck à l’adresse
  <a href="https://opengameart.org/content/80-cc0-creature-sfx">&lt;https://opengameart.org/content/80-cc0-creature-sfx&gt;</a> sous licence CC0-1.0
  pour :
  – « wizard_come_2.mp3 » en 2026 après raccourcissement et conversion,
  – « wizard_leave_2.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_come_2.mp3 » en 2026 après raccourcissement et conversion,
  – « monster_fall_2.mp3 » en 2026 après raccourcissement et conversion,
  – « human_come_2.mp3 » en 2026 après raccourcissement et conversion,
  – « human_fall_2.mp3 » en 2026 après raccourcissement et conversion ;
– « 8bit SFX » par celestialghost8 à l’adresse
  <a href="https://opengameart.org/content/8bit-sfx">&lt;https://opengameart.org/content/8bit-sfx&gt;</a> sous licence CC0-1.0 pour :
  – « buttons_pause_2.mp3 » en 2026 après raccourcissement et conversion,
  – « buttons_resume_2.mp3 » en 2026 après raccourcissement et conversion.

Les ressources originales :
– correspondent aux fichiers suivants :
  – « pen_0.png »,
  – « texts_0.txt »,
  – « pen_1.png »,
  – « texts_1.txt »,
  – « pen_2.png »,
  – « texts_2.txt »,
  – « frame_3.png »,
  – « panel_3.png »,
  – « buttons_3.png »,
  – « font_3.png »,
  – « kingdom_3.png »,
  – « barricade_3.png »,
  – « spell_3.png »,
  – « pen_3.png »,
  – « wizard_3.png »,
  – « monster_3_0.png »,
  – « monster_3_1.png »,
  – « monster_3_2.png »,
  – « monster_3_3.png »,
  – « human_3_0.png »,
  – « human_3_1.png »,
  – « caption_3.png »,
  – « theme_3.mp3 »,
  – « buttons_pause_3.mp3 »,
  – « buttons_resume_3.mp3 »,
  – « wizard_come_3.mp3 »,
  – « wizard_leave_3.mp3 »,
  – « monster_come_3.mp3 »,
  – « monster_fall_3.mp3 »,
  – « human_come_3.mp3 »,
  – « human_fall_3.mp3 »,
  – « texts_3.txt »,
  – « loading_title.png »,
  – « loading_copyright.png » ;
– sont distribuées sous licence GPL-3.0-or-later.

    <span id="5.3"><a href="#Table des matières">5.3. Fichier exécutable</a></span>
    -----------------------

Le fichier exécutable :
– inclut des éléments sous leurs propres conditions de licence ;
– est distribué sous licence GPL-3.0-or-later.

Les éléments inclus dans le fichier exécutable sont les suivants :
– modules Python du code source :
  – compilés en code à octets,
  – sous licence GPL-3.0-or-later ;
– ressources :
  – extraites chacune dans un fichier distinct lors de l’exécution,
  – conservant leurs conditions de licence ;
– Python 3.15.0 à l’adresse
  <a href="https://www.python.org/downloads/release/python-3150/">&lt;https://www.python.org/downloads/release/python-3150/&gt;</a> sous licence
  PSF-2.0 ;
– dépendances de Python 3.15.0 suivantes :
  – bzip2 sous licence bzip2-1.0.6,
  – libffi sous licence MIT,
  – liblzma sous licence 0BSD,
  – libmpdec sous licence BSD-2-Clause,
  – OpenSSL sous licence Apache-2.0,
  – pyzstd sous licence BSD-3-Clause,
  – Zstandard sous licence BSD-3-Clause ;
– pygame-ce 2.5.8 à l’adresse <a href="https://pypi.org/project/pygame-ce/2.5.8/">&lt;https://pypi.org/project/pygame-ce/2.5.8/&gt;</a> sous
  licence LGPL-2.1-or-later ;
– dépendances de pygame-ce 2.5.8 suivantes :
  – FreeType sous licence FTL,
  – HarfBuzz sous licence MIT,
  – libjpeg-turbo sous licence IJG,
  – libxmp sous licence MIT,
  – Ogg sous licence BSD-3-Clause,
  – Opus sous licence BSD-3-Clause,
  – opusfile sous licence BSD-3-Clause,
  – PNG sous licence libpng-2.0,
  – PortMidi sous licence MIT,
  – SDL sous licence Zlib,
  – SDL_image sous licence Zlib,
  – SDL_mixer sous licence Zlib,
  – SDL_ttf sous licence Zlib,
  – TIFF sous licence libtiff,
  – TiMidity à l’adresse
    <a href="https://github.com/libsdl-org/SDL_mixer/releases/tag/release-2.8.2">&lt;https://github.com/libsdl-org/SDL_mixer/releases/tag/release-2.8.2&gt;</a> sous
    licence GPL-2.0-or-later,
  – WavPack sous licence BSD-3-Clause,
  – WebP sous licence BSD-3-Clause,
  – zlib sous licence Zlib ;
– PyInstaller 6.22.3 à l’adresse <a href="https://pypi.org/project/pyinstaller/6.22.3/">&lt;https://pypi.org/project/pyinstaller/6.22.3/&gt;</a>
  sous licence GPL-2.0-or-later WITH Bootloader-exception.

La reconstruction du fichier exécutable est possible comme suit :
– exécution du fichier de commandes « install.bat » ;
– modification éventuelle de pygame-ce 2.5.8 :
  – selon la procédure décrite à l’adresse
    <a href="https://pypi.org/project/pygame-ce/2.5.8/">&lt;https://pypi.org/project/pygame-ce/2.5.8/&gt;</a>,
  – via l’archive du code source de pygame-ce 2.5.8 dans le dossier « docs »,
  – en remplacement de la version installée dans l’environnement virtuel ;
– exécution du fichier de commandes « build.bat ».

Les mentions suivantes concernent FreeType et libjpeg-turbo :
– « Portions of this software are copyright © 2021, 2023 The FreeType Project
  (www.freetype.org).  All rights reserved. » ;
– « this software is based in part on the work of the Independent JPEG Group ».

    <span id="5.4"><a href="#Table des matières">5.4. Annexes et présent document</a></span>
    --------------------------------

Le dossier « docs » contient les éléments suivants :
– fichiers de licences :
  – pour le code source et les scripts et les ressources,
  – nommés « LICENSE_X.txt » avec « X » comme identifiant de licence ;
– fichiers d’attributions :
  – pour les éléments inclus dans le fichier exécutable,
  – nommés « NOTICE_X.txt » avec « X » comme nom d’élément ;
– archive du code source de pygame-ce 2.5.8 :
  – nommée « SOURCE_CODE_pygame-ce.tar.gz » ;
– fichiers d’image :
  – représentant l’intérieur de la fenêtre à différents instants,
  – reproduisant des ressources conservant leurs conditions de licence,
  – affichant des textes sous licence GPL-3.0-or-later,
  – sous licence GPL-3.0-or-later pour l’arrangement des ressources.

Le présent document :
– se trouve à l’adresse
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/v1/lisezmoi.txt">&lt;https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/</a>
  <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python/releases/download/v1/lisezmoi.txt">v1/lisezmoi.txt&gt;</a> ;
– est distribué sous licence GPL-3.0-or-later.

  <span id="6"><a href="#Table des matières">6. Informations utiles</a></span>
  ======================

Contactez l’auteur :
– à l’adresse <a href="mailto:pierre.halipre@mailo.com">&lt;pierre.halipre@mailo.com&gt;</a> ;
– pour toute question ;
– pour signaler une anomalie.

Retrouvez « Chasse à l’ogre » :
– à l’adresse <a href="https://github.com/pierre-halipre/chasse-a-l-ogre-python">&lt;https://github.com/pierre-halipre/chasse-a-l-ogre-python&gt;</a> ;
– pour suivre ses actualités.

===============================================================================
                       « Copyright 2026 Pierre Halipré »
===============================================================================

</pre>
