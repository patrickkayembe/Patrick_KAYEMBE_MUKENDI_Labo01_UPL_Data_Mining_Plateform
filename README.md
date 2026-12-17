# LAB-01 — UPL Mining Data Platform : Infrastructure Setup

**Étudiant :** KAYEMBE MUKENDI Patrick — Master 2, Faculté des Sciences Informatiques, UPL
**Cours :** Entrepôts de données : modélisation multidimensionnelle — Dr Dahouda MWAMBA

Mise en place et vérification de l'infrastructure de base de la plateforme de données
minière : Ubuntu Server, Python/Kedro, Data Lake MinIO et entrepôt SQL Server `UPL_DWH`.

## Architecture

| Composant | Machine | Rôle |
|---|---|---|
| Ubuntu Server 24.04 LTS | VM VirtualBox | Environnement de développement Data Engineering |
| Python 3.11 + `.venv_lab` | VM | Langage et environnement isolé |
| Kedro 1.9 | VM | Organisation des pipelines ETL |
| MinIO (Docker) | VM | Data Lake S3 : `upl-bronze`, `upl-silver`, `upl-gold` |
| SQL Server 2019 Express (`.\SQLEXPRESS01`) | Windows (hôte) | Entrepôt de données `UPL_DWH` |
| ODBC Driver 18 + pyodbc | VM | Connexion Python → SQL Server |

Couches du Data Lake :

| Bucket | Couche | Contenu |
|---|---|---|
| `upl-bronze` | Raw / Landing | Données sources brutes, conservées telles que reçues |
| `upl-silver` | Cleaned / Standardized | Données nettoyées et normalisées |
| `upl-gold` | Curated / Analytics-ready | Données prêtes pour l'analyse et l'entrepôt |

## Réseau

La VM utilise le mode **NAT de VirtualBox**, l'équivalent du réseau **VMnet8** de VMware :

- la VM reçoit l'adresse `10.0.2.15` et accède à Internet via le PC hôte ;
- le PC Windows est joignable depuis la VM à l'adresse **`10.0.2.2`** (option
  `--nat-localhostreachable1 on` activée) ;
- des redirections de ports permettent l'accès depuis Windows :
  SSH `2222→22`, MinIO `9000→9000` et `9001→9001`.

## Prérequis

- Windows 10/11 avec VirtualBox 7, VS Code (extension Remote - SSH) et SQL Server
  (TCP/IP activé sur le port 1433, mode d'authentification mixte, règle de pare-feu entrante TCP 1433).
- VM Ubuntu Server 24.04 LTS (2 vCPU, 7 Go de RAM, 25 Go de disque).

## Contenu du dépôt

| Élément | Description |
|---|---|
| `Rapport_LAB01.pdf` | Rapport technique |
| `Screenshots/` | Captures 01 à 14 (preuves) |
| `Scripts/` | `test_minio.py`, `test_sqlserver.py`, `create_buckets.py`, `test_network.sh` |
| `sql/` | Création de `UPL_DWH`, du login `upl_etl`, requêtes de vérification |
| `docker-compose.yml` | Déploiement de MinIO (identifiants lus dans `.env`) |
| `requirements.txt` | Dépendances Python |
| `.env.example` | Modèle de configuration, sans aucun secret |

## Installation (sur la VM Ubuntu)

```bash
# 1. Dépendances système
sudo apt update && sudo apt upgrade -y
sudo apt install -y build-essential software-properties-common curl git unixodbc-dev docker.io docker-compose-v2
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt install -y python3.11 python3.11-venv python3.11-dev

# 2. Projet et environnement Python
git clone <URL_DU_DEPOT> ~/mining-data-platform
cd ~/mining-data-platform
python3.11 -m venv .venv_lab
source .venv_lab/bin/activate
pip install -r requirements.txt

# 3. Secrets (ne jamais publier .env)
cp .env.example .env
nano .env

# 4. ODBC Driver 18 for SQL Server
curl -fsSLO https://packages.microsoft.com/config/ubuntu/24.04/packages-microsoft-prod.deb
sudo dpkg -i packages-microsoft-prod.deb && rm packages-microsoft-prod.deb
sudo apt update && sudo ACCEPT_EULA=Y apt install -y msodbcsql18

# 5. MinIO
docker compose up -d
python Scripts/create_buckets.py
```

## Préparation de SQL Server (sur Windows, dans SSMS)

1. Exécuter `sql/01_create_upl_dwh.sql`.
2. Remplacer `<MOT_DE_PASSE>` puis exécuter `sql/02_create_upl_etl.sql`.
3. Contrôler avec `sql/03_verifications.sql`.

Permissions prévues pour `upl_etl` dans `UPL_DWH` : `db_datareader`, `db_datawriter`, `db_ddladmin`.

## Tests

```bash
source .venv_lab/bin/activate
python Scripts/test_minio.py      # disponibilité des 3 buckets
./Scripts/test_network.sh         # connectivité Ubuntu -> Windows (10.0.2.2:1433)
python Scripts/test_sqlserver.py  # connexion Python -> SQL Server
```

## Difficultés rencontrées et solutions

| Difficulté | Cause | Solution |
|---|---|---|
| Échec du téléchargement de `quay.io/minio/minio` (401) | Images MinIO communautaires retirées en 2026 | Fork communautaire `pgsty/minio` |
| Client `mc` indisponible | Distribution arrêtée | Buckets créés via l'API S3 (boto3) |
| Pas d'adresse IP en mode pont | Réseau hôte incompatible avec le mode pont | NAT + redirection de ports |
| `10.0.2.2:1433` injoignable | VirtualBox 7 bloque l'accès à l'hôte par défaut | `VBoxManage modifyvm ... --nat-localhostreachable1 on` |
| Erreur SQL 18456 | Deux instances (SQLEXPRESS, SQLEXPRESS01) ; login créé sur la mauvaise | Login créé sur `SQLEXPRESS01`, qui écoute sur 1433 |
| Python 3.12 par défaut | Ubuntu 24.04 | Python 3.11 via le dépôt deadsnakes |
| Console MinIO inaccessible sur `localhost:9001` | Port 9001 de Windows occupé à la fois par VS Code (transfert automatique de ports) et par VirtualBox (`netstat -ano`, `tasklist`) | Transfert automatique de VS Code désactivé |

## Sécurité

Aucun mot de passe n'est versionné. Les secrets sont dans `.env` (exclu par `.gitignore`) ;
seul `.env.example` est publié. `TrustServerCertificate=yes` n'est utilisé qu'en laboratoire
(certificat auto-signé) ; le chiffrement reste actif (`Encrypt=yes`).
