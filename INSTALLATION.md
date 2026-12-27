# BDE-Vote · Installation sur Windows avec VS Code

J’ai mis la structure Django et les premières migrations sur la branche `main`. Chacun aura sa propre base PostgreSQL sur son ordinateur. Les comptes et les données de test que je crée chez moi n’apparaîtront donc pas chez vous.

- **Tu as déjà cloné le dépôt et installé les logiciels ?** Commence à l’étape 2A, même si tu ne vois que le README.
- **Tu pars de zéro ?** Commence à l’étape 1 puis suis le parcours 2B.
- **Le projet fonctionne déjà chez toi ?** Passe à l’étape 7.

Sauf à l’étape 4 dans pgAdmin, tape les commandes une par une dans le terminal de VS Code. Si une commande échoue, consulte le tableau à la fin avant de continuer.

## 1. Installer les logiciels sur Windows

Installe seulement ce qui te manque. Tu peux garder les dossiers par défaut. Pour [VS Code](https://code.visualstudio.com/download), choisis Windows puis ouvre l’installateur téléchargé. Dans VS Code, ouvre **Extensions** avec Ctrl + Maj + X et installe **Python** de Microsoft.

1. Installe [Git pour Windows](https://git-scm.com/download/win).
2. Sur la [page Python 3.12.10](https://www.python.org/downloads/release/python-31210/), va dans **Files** et choisis **Windows installer (64-bit)** pour un PC x64. Si tu as déjà Python 3.12, garde-le.
3. Ouvre la [page PostgreSQL pour Windows](https://www.postgresql.org/download/windows/), puis **Download the installer**. Choisis la dernière version **17.x** pour Windows x86-64.
4. Garde **PostgreSQL Server**, **pgAdmin 4** et **Command Line Tools**. Choisis un mot de passe pour le compte administrateur PostgreSQL appelé `postgres`. Note le port proposé, souvent 5432 ou 5433. Tu peux décocher Stack Builder à la fin.

Ferme et rouvre VS Code. Clique sur **Terminal → Nouveau terminal**. Si besoin, choisis **PowerShell** dans le menu à côté du bouton **+** du terminal.

~~~powershell
git --version
py -3.12 --version
~~~

Tu dois voir une version de Git et **Python 3.12.x**. Si une autre version de Python est déjà installée, tu peux la garder.

## 2. Ouvrir le projet

Choisis **A ou B**. Les commandes Git sont les mêmes pour les trois systèmes.

### A. Tu as déjà cloné le dépôt

Dans VS Code, clique sur **Fichier → Ouvrir un dossier** et choisis le dossier **app-django-election-bde** qui contient le README. Ouvre **Terminal → Nouveau terminal** en haut de la fenêtre. Tape cette commande et valide avec Entrée.

~~~powershell
git status
~~~

- Si tu lis **working tree clean**, tu peux continuer.
- Si tu vois des fichiers modifiés ou nouveaux, garde-les. Avant de changer de branche, indique au groupe sur quelle branche tu es et quels fichiers tu as déjà modifiés. Inutile de supprimer le dossier ou de le cloner une deuxième fois.

Une fois le dossier propre, exécute ces deux commandes une par une.

~~~powershell
git switch main
git pull --ff-only origin main
~~~

La première ouvre la branche commune. La deuxième récupère sa dernière version. Passe à la vérification ci-dessous.

### B. Tu n’as pas encore cloné le dépôt

Dans VS Code, ouvre **Fichier → Ouvrir un dossier** et choisis **Documents**. Dans **Terminal → Nouveau terminal**, lance cette commande.

~~~powershell
git clone https://github.com/nabikonan/app-django-election-bde.git
~~~

Ouvre maintenant **Fichier → Ouvrir un dossier → Documents → app-django-election-bde**, puis un nouveau terminal.

### Vérification

Dans l’explorateur de VS Code, cherche **manage.py**, **requirements.txt** et **.env.example**. Si tu vois encore uniquement README.md, vérifie que tu as ouvert le bon dossier et que le pull a réussi. Ne lance pas startproject toi-même.

À partir d’ici, lance les commandes dans le dossier qui contient **manage.py**. Si une commande échoue, corrige l’erreur avant de passer à la suivante.

## 3. Préparer Python

Crée ton environnement une seule fois. Il garde les bibliothèques de BDE-Vote séparées de celles de tes autres projets.

**Windows · PowerShell**

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
~~~

Si PowerShell refuse l’activation, ouvre le menu à côté du **+** du terminal, choisis **Command Prompt** et tape `.venv\Scripts\activate.bat`.

**Pour tout le monde** • Vérifie que tu vois `(.venv)`, puis lance les commandes suivantes.

~~~powershell
python --version
python -m pip install -r requirements.txt
python -m pip check
~~~

Tu dois obtenir Python 3.12.x puis **No broken requirements found**. Django fait partie des bibliothèques installées.

Dans VS Code, fais **Ctrl + Maj + P → Python: Select Interpreter** et sélectionne le Python du dossier `.venv` de ce projet.

## 4. Créer la base PostgreSQL

Si tu as déjà créé le compte `bde_vote_user` et la base `bde_vote`, passe à l’étape 5.

### Dans pgAdmin 4

1. Ouvre **pgAdmin 4** depuis le menu Démarrer. Dans la colonne de gauche, déroule **Servers → PostgreSQL 17**. Entre le mot de passe de `postgres` choisi pendant l’installation.
2. Si le serveur n’apparaît pas, fais un clic droit sur **Servers → Register → Server**. Dans **General**, indique PostgreSQL 17. Dans **Connection**, indique localhost, le port de l’installation, la base postgres et l’utilisateur postgres.
3. Sous PostgreSQL 17, déroule **Databases**. Clic droit sur **postgres → Query Tool**. Dans l’éditeur SQL, tape `SHOW port;` et clique sur le bouton d’exécution. Note le nombre affiché dans **Data Output**.
4. Clic droit sur **Login/Group Roles → Create → Login/Group Role**. Dans **General**, donne le nom `bde_vote_user`. Dans **Definition**, choisis un mot de passe propre au projet. Dans **Privileges**, active **Can login**, laisse **Superuser** désactivé et clique sur **Save**.
5. Clic droit sur **Databases → Create → Database**. Indique `bde_vote` comme nom et sélectionne `bde_vote_user` dans **Owner**. Enregistre. La base doit apparaître dans **Databases**.

## 5. Relier Django à ta base

1. Dans l’explorateur de VS Code, copie **.env.example**, colle la copie à côté de **manage.py** et renomme la copie **.env**. Si **.env** existe déjà, conserve-le.
2. Pour une première installation, génère ta clé Django dans le terminal de VS Code avec cette commande.

~~~powershell
python -c "import secrets; print(secrets.token_urlsafe(50))"
~~~

3. Colle la clé obtenue dans **.env** à la place de `ma_cle`. Remplace `mon_mot_de_passe` par celui de **bde_vote_user** et indique ton port à la dernière ligne. Enregistre le fichier.

~~~dotenv
SECRET_KEY='ma_cle'
DEBUG=True
DB_NAME=bde_vote
DB_USER=bde_vote_user
DB_PASSWORD='mon_mot_de_passe'
DB_HOST=localhost
DB_PORT=5432
~~~

**Garde tes valeurs privées dans .env.** Le fichier .env.example reste un modèle sans secrets. Avant de publier du code, vérifie que Git ignore ton fichier local.

~~~powershell
git check-ignore .env
~~~

Résultat attendu : `.env`. Si rien ne s’affiche, vérifie le fichier .gitignore avant de faire un commit.

## 6. Créer les tables et lancer le site

Les migrations sont les fichiers qui décrivent la création des tables. Elles sont déjà dans le dépôt. Applique-les à ta base locale avec `migrate`.

~~~powershell
python manage.py check --database default
python manage.py migrate
python manage.py showmigrations comptes elections
~~~

Tu dois voir **[X] 0001_initial** sous comptes et elections. Si Django indique **No migrations to apply**, ta base est déjà à jour.

Pour te connecter à l’administration, crée ton propre compte local une seule fois avec `python manage.py createsuperuser`. Renseigne un nom d’utilisateur, un matricule de test unique, un e-mail et un mot de passe. Le terminal masque le mot de passe pendant la saisie.

~~~powershell
python manage.py runserver
~~~

Ouvre [l’administration Django](http://127.0.0.1:8000/admin/). Connecte-toi avec le nom d’utilisateur et le mot de passe du compte Django. Dans **Comptes → Utilisateurs**, vérifie que son rôle est **Administrateur** et corrige-le si besoin. Le compte PostgreSQL sert uniquement à la connexion à la base.


## 7. Reprendre le travail

Dans VS Code, rouvre **app-django-election-bde** puis **Terminal → Nouveau terminal**. Pour relancer le site dans PowerShell, il suffit de faire ceci.

~~~powershell
.\.venv\Scripts\Activate.ps1
python manage.py runserver
~~~

Pour arrêter le serveur, utilise **Ctrl + C**. Si tu as récupéré de nouveaux fichiers, relance `python -m pip install -r requirements.txt` si les dépendances ont changé, puis `python manage.py migrate` avant de redémarrer.

### Commencer à coder sur sa branche

Depuis la branche main à jour, crée ta branche une seule fois. Choisis la commande de ta partie.

| Partie | Commande |
|---|---|
| Mariama · campagnes | `git switch -c feature/campagnes` |
| Konan · vote | `git switch -c feature/vote` |
| Adam · comptes | `git switch -c feature/comptes` |

La prochaine fois, vérifie ta branche avec `git status`. Si elle existe déjà, utilise par exemple `git switch feature/campagnes` sans le `-c`.

Si tu modifies un modèle, lance `python manage.py makemigrations` puis `python manage.py migrate`. Ajoute les fichiers de migration au même commit que le modèle. Si tu récupères simplement les migrations d’un autre membre, seul `migrate` est nécessaire.

### Si ça bloque

| Message | Première vérification |
|---|---|
| No module named django | Vérifie que .venv est actif et reprends l’étape 3. |
| Connection refused | Vérifie que PostgreSQL 17 tourne et que DB_PORT correspond au port relevé. |
| Password authentication failed | Vérifie le mot de passe de bde_vote_user dans .env. |
| Port 8000 déjà utilisé | Lance `python manage.py runserver 8001` et ouvre http://127.0.0.1:8001/admin/. |

Si tu bloques encore, envoie dans le groupe la commande et le message d’erreur en masquant les informations privées.
