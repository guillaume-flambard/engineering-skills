# Cahier des charges : réservation en ligne, médiathèque de Bellerive-sur-Ondre

Exemple fictif, écrit pour tester le skill `build-roadmap-page`. La ville, les personnes et les chiffres sont inventés.

## 1. Contexte

1.1. La médiathèque municipale prête 40 000 documents par an. Les usagers réservent aujourd'hui au comptoir ou par téléphone.

1.2. Le catalogue vit dans le logiciel de gestion de la bibliothèque (le SIGB), qui expose une API en lecture et en écriture pour les réservations.

## 2. Objectif

2.1. Permettre à un usager inscrit de chercher un document et de le réserver en ligne, depuis un téléphone ou un ordinateur.

2.2. Prévenir l'usager quand sa réservation est prête, par courriel, et par SMS s'il l'a accepté.

## 3. Lots

3.1. **Lot 1, recherche et réservation.** Une page de recherche dans le catalogue et un bouton « Réserver » pour l'usager connecté avec sa carte de lecteur.

3.2. **Lot 2, avis de mise à disposition.** Un courriel quand le document est prêt, et un SMS pour les usagers qui l'ont accepté. Le consentement est recueilli dans le compte de l'usager.

3.3. **Lot 3, en option.** Un tableau de bord pour l'équipe : réservations du jour, documents à sortir des rayons. À chiffrer à part.

## 4. Contraintes

4.1. Le site doit respecter le RGAA (accessibilité des sites publics).

4.2. Les données des usagers restent hébergées en France. Le traitement des numéros de téléphone est validé par le délégué à la protection des données (DPO) de la ville avant toute mise en service du SMS.

4.3. Hors périmètre : le paiement des pénalités, une application mobile, le remplacement du SIGB.

## 5. Calendrier

5.1. Durée : six semaines à partir de la réunion de lancement.

5.2. Maquettes validées par la directrice de la médiathèque en fin de semaine 2.

5.3. Recette par l'équipe de la médiathèque en semaine 6, puis mise en ligne.

## 6. Acteurs

6.1. Mme Lemaire, directrice de la médiathèque : elle commande et valide.

6.2. Le service informatique de la ville : il ouvre les accès à l'API du SIGB et héberge le site.

6.3. Le DPO de la ville : il valide le traitement des numéros de téléphone.

6.4. L'équipe de la médiathèque : elle fait la recette et utilisera le tableau de bord.

## 7. Livrables

7.1. Le code source, la documentation d'installation et un guide d'une page pour l'équipe.
