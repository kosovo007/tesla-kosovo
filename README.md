# Escale — Portail pour navigateur embarqué

Portail web personnel indépendant, conçu pour un navigateur embarqué.

## Fonctions
- Navigation principale : Accueil, Audio, Vidéo, Navigation et Infos.
- Favoris et raccourcis personnalisés conservés localement dans le navigateur.
- Thèmes sombre et clair.
- Mode Conduite / Stationné manuel : le mode Conduite masque les contenus vidéo et arrête le lecteur vidéo ; il ne détecte pas l'état réel du véhicule et ne remplace pas les verrouillages de sécurité.
- Bouton Plein écran utilisant l'API native du navigateur, uniquement lorsque le mode Stationné est sélectionné.
- Reprendre : dernier raccourci consulté conservé localement sur l'appareil.
- Radio : raccourcis vers les lecteurs officiels, dont RMC (https://rmc.bfmtv.com/en-direct/). Le dock fixe ouvre le lecteur de la station ; il ne rediffuse pas de flux propriétaire.
- Match : calendrier public ESPN à titre indicatif, équipes favorites locales et liens RTS / blue Sport.
- Actualités : liens directs vers les rubriques RTS Actu, Économie et Sport, ainsi que BBC, Reuters et France 24. Escale ne récupère et ne republie aucun titre RTS.
- IPTV : URL M3U ou URL Xtream préparée dans la page, sans stockage persistant ni proxy du portail.

## Confidentialité IPTV
Les URL et identifiants saisis restent en mémoire dans l'onglet. Ils ne sont pas envoyés à Escale, GitHub Actions ou un service proxy et ne sont pas enregistrés dans le dépôt ou localStorage. Lorsque l'utilisateur charge une playlist, le navigateur contacte directement le fournisseur : celui-ci reçoit nécessairement les identifiants. Une requête cross-origin peut échouer si le fournisseur n'autorise pas CORS. Les URL HTTP sont refusées depuis cette page HTTPS (contenu mixte). La lecture dépend du format, du codec et du support HLS natif ou HLS.js du navigateur.

## Vérifications automatisées\nLe workflow `Check Escale` vérifie la syntaxe Python et JavaScript, les identifiants HTML dupliqués, la présence des principales commandes, les liens éditoriaux directs et l'absence de chargement du digest RSS. Ces contrôles statiques ne remplacent pas les essais sur le navigateur embarqué.\n\n## Fonctions non intégrées
- Le transfert téléphone → voiture par QR nécessite un relais HTTPS sécurisé avec stockage temporaire, jetons à usage unique, expiration et suppression automatique. GitHub Pages seul ne peut pas recevoir ni remettre une configuration depuis le téléphone ; aucun relais externe n'est actuellement provisionné. Les identifiants IPTV ne doivent jamais être placés dans un QR public ou une URL de suivi.
- Les alertes buts/penalties en direct ne sont pas activées : aucune source d'événements fiable et autorisée n'a encore été intégrée pour toutes les compétitions demandées. Le calendrier ESPN actuel est indicatif et ne suffit pas à garantir les événements de penalty.

## Publication
GitHub Pages est configuré pour publier depuis main. Les changements de cette proposition sont sur feature/escale-refresh et ne seront pas publiés tant que la PR n'aura pas été fusionnée.

## Sécurité et limites
- Ne pas utiliser vidéo ou jeux en conduisant. Le mode Conduite est un filtre d'interface manuel, pas un dispositif de sécurité.
- Le calendrier sportif ESPN est utilisé comme source indicative ; les conditions applicables et la couverture doivent être vérifiées avant tout usage élargi. Une indisponibilité affiche un message de repli vers RTS Sport.
- Aucun flux RSS RTS n'est aspiré, copié ou republié par le dépôt ou le site.
- Le navigateur embarqué peut limiter les fenêtres, codecs, scripts tiers, CORS ou stockage local.
- Projet indépendant, sans affiliation ni approbation d'un constructeur automobile ou d'un diffuseur.
