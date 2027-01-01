# Escale — Portail pour navigateur embarqué

Portail web personnel indépendant, conçu pour un navigateur embarqué.

## Fonctions
- Navigation principale : Accueil, Audio, Vidéo, Navigation et Infos.
- Favoris et raccourcis personnalisés conservés localement dans le navigateur.
- Thèmes sombre et clair.
- Mode Conduite / Stationné manuel : le mode Conduite masque les contenus vidéo et arrête le lecteur vidéo ; il ne détecte pas l'état réel du véhicule et ne remplace pas les verrouillages de sécurité.
- Radio : raccourcis vers les lecteurs officiels, dont RMC (https://rmc.bfmtv.com/en-direct/). Le dock fixe ouvre le lecteur de la station ; il ne rediffuse pas de flux propriétaire.
- Match : calendrier public ESPN à titre indicatif, équipes favorites locales et liens RTS / blue Sport.
- Actualités : digest personnel de titres RTS issus du flux RSS indiqué comme réservé à un usage privé. Le workflow ne copie que titres, liens et dates, cinq au maximum par catégorie lorsqu'ils sont disponibles.
- IPTV : URL M3U ou URL Xtream préparée dans la page, sans stockage persistant ni proxy du portail.

## Confidentialité IPTV
Les URL et identifiants saisis restent en mémoire dans l'onglet. Ils ne sont pas envoyés à Escale, GitHub Actions ou un service proxy et ne sont pas enregistrés dans le dépôt ou localStorage. Lorsque l'utilisateur charge une playlist, le navigateur contacte directement le fournisseur : celui-ci reçoit nécessairement les identifiants. Une requête cross-origin peut échouer si le fournisseur n'autorise pas CORS. Les URL HTTP sont refusées depuis cette page HTTPS (contenu mixte). La lecture dépend du format, du codec et du support HLS natif ou HLS.js du navigateur.

## Publication
GitHub Pages est configuré pour publier depuis main. Les changements de cette proposition sont sur feature/escale-refresh et ne seront pas publiés tant que la PR n'aura pas été fusionnée.

## Sécurité et limites
- Ne pas utiliser vidéo ou jeux en conduisant. Le mode Conduite est un filtre d'interface manuel, pas un dispositif de sécurité.
- Les calendriers sportifs ESPN utilisés ici sont une source publique non contractuelle ; disponibilité et couverture peuvent varier.
- Le flux RSS RTS consulté est indiqué comme « usage privé exclusivement » ; le digest reste destiné à un usage personnel.
- Le navigateur embarqué peut limiter les fenêtres, codecs, scripts tiers, CORS ou stockage local.
- Projet indépendant, sans affiliation ni approbation d'un constructeur automobile ou d'un diffuseur.
