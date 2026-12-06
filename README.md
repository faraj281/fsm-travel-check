# Relais · FSM Travel Check

Simulateur de déplacement pour dispatcher ServiceNow FSM. Compare plusieurs techniciens pour une Work Order Task avant de proposer une fenêtre au client.

## Essayer
Télécharger le dépôt et ouvrir **index.html** dans un navigateur moderne. Aucun build, service distant ou compte requis pour la démonstration. Les exemples sont fictifs. Modifier les horaires ou ajouter un technicien. Les résultats et les barres de durée se recalculent à la saisie. Sauvegarder puis recharger une simulation sur le même navigateur, ou imprimer la synthèse.

## Calcul
Arrivée = fin de mission précédente + trajet estimé + aléa. Début = maximum entre arrivée et ouverture. Fin = début + durée sur site. Une marge négative indique combien de minutes manquent avant fermeture. Le classement maximise la marge puis minimise le temps de déplacement avec aléa. Chaque barre représente les proportions du scénario individuel. Les heures sont exprimées dans le fuseau du navigateur. Le modèle accepte des dates distinctes pour les interventions de nuit.

Dans le scénario Casablanca, Yassine finit à 09:40, roule 35 minutes et travaille 45 minutes. Il finit à 11:00 pour une fermeture à 10:45. Ajouter 15 minutes à la fenêtre le rend compatible. Deux autres profils permettent de comparer attente et trajet.

## Installer dans ServiceNow
Sur une instance de développement avec FSM, en scope Global et sur le formulaire classique de **wm_task** :
1. Créer une UI Page **u_fsm_travel_check**. Copier le contenu de **servicenow-page.xml** dans HTML et **servicenow-client.js** dans Client script. Enregistrer.
2. Créer une UI Action sur **Work Order Task [wm_task]**, nommée **Comparer les trajets**. Cocher Active, Client, Form button et Show update. Désactiver Show insert. Dans Onclick saisir `return openTravelCheck();`. Dans Script copier **servicenow-action.js**.
3. Ouvrir une WOT enregistrée. Cliquer sur le bouton, vérifier son numéro, saisir le créneau et les données des techniciens. Les scénarios sauvegardés sont isolés par numéro de tâche et origine du navigateur.
4. Contrôler avec un rôle dispatcher autorisé sur la PDI. La compatibilité du dialogue, les ACL et la politique iframe de l’instance doivent être validées sur place. Cette version cible le formulaire classique.

Les horaires et trajets sont saisis manuellement. Le résultat est une simulation locale, sans modification des affectations, réservation client ni calcul GPS. Les compétences, le stock, les congés et le trajet vers la mission suivante restent à vérifier dans le planning FSM.

## Développement
Le code de référence est **index.html**. Après modification, exécuter `python3 build-ui-page.py` pour actualiser le module ServiceNow. Pour le test navigateur, utiliser Python avec Playwright et Chromium : `python3 -m pip install playwright`, `python3 -m playwright install chromium`, puis `python3 test_app.py`. La variable CHROMIUM peut désigner un exécutable Chromium déjà installé.
