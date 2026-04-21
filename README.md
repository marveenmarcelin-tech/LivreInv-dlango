Application Bibliothèque – Django CRUD Sécurisé

Description du projet
Cette application web est une bibliothèque en ligne développée avec Django.
Elle permet aux utilisateurs de gérer une liste de livres avec des fonctionnalités CRUD (Create, Read, Update, Delete).
Chaque livre est associé à un utilisateur (propriétaire), ce qui garantit la sécurité des données.

Fonctionnalités principales

Authentification
- Inscription (Register)
- Connexion (Login)
- Déconnexion (Logout)

 Gestion des livres (CRUD)
- Create : Ajouter un livre
- Read : Voir la liste et les détails des livres
- Update : Modifier un livre (seulement si vous êtes le propriétaire)
- Delete : Supprimer un livre (seulement si vous êtes le propriétaire)

 Sécurité
- Un utilisateur doit être connecté pour ajouter, modifier ou supprimer
- Un utilisateur ne peut modifier ou supprimer que ses propres livres

 Interface utilisateur
- Interface réalisée avec Bootstrap pour un design simple et responsive

 Technologies utilisées
- Python
- Django
- HTML / CSS
- Bootstrap

 Installation et exécution
1. Cloner le projet
git clone <lien_github>
cd monprojet

2. Créer un environnement virtuel
python -m venv env
env\Scripts\activate   # Windows

3. Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

4. Lancer le serveur
python manage.py runserver

6. Accéder à l'application
http://127.0.0.1:8000/

Structure du projet
monprojet/
│
├── manage.py
├── README.md
├── requirements.txt
│
├── appcrud/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
│       ├── base.html
│       ├── liste.html
│       ├── form.html
│       ├── detail.html
│       ├── login.html
│       └── register.html

👤 Auteur
- Nom : Marveen Marcelin
- Cours : LOG3300 – Développement d’applications web
- Session : Hiver 2026
