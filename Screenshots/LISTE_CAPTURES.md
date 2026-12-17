# Captures d'écran obligatoires — commande et légende

Avant chaque capture : `clear`. Ne jamais afficher le contenu de `.env`.

| N° | Fichier | Où / commande | Légende |
|---|---|---|---|
| 01 | 01_ubuntu.png | VM : `lsb_release -a && hostnamectl && free -h && nproc && df -h /` | Ubuntu Server 24.04 LTS opérationnel |
| 02 | 02_repertoire_projet.png | VM : `cd ~/mining-data-platform && pwd && tree -a -L 2 -I '.venv_lab'` | Répertoire ~/mining-data-platform créé |
| 03 | 03_venv_lab.png | VM : `source .venv_lab/bin/activate && which python` | Environnement .venv_lab activé |
| 04 | 04_python_kedro.png | VM : `python --version && kedro --version` | Versions Python 3.11 et Kedro 1.9 |
| 05 | 05_minio_service.png | VM : `docker ps && curl -I http://localhost:9000/minio/health/live` | Conteneur MinIO actif et en bonne santé |
| 06 | 06_minio_console.png | Navigateur Windows : http://localhost:9001 | Console MinIO avec upl-bronze, upl-silver, upl-gold |
| 07 | 07_reseau_ubuntu.png | VM : `ip -4 addr && ip route` | Adresse 10.0.2.15 et passerelle NAT 10.0.2.2 |
| 08 | 08_reseau_windows.png | Windows cmd : `ipconfig` + VirtualBox > Réseau > Redirection de ports | Configuration réseau de l'hôte et ports redirigés |
| 09 | 09_sqlserver_service.png | Configuration Manager > Services SQL Server | Service SQL Server (SQLEXPRESS01) en cours d'exécution |
| 10 | 10_port_1433.png | Windows cmd : `netstat -ano \| findstr :1433` + propriétés TCP/IP (IPAll) | SQL Server en écoute sur TCP 1433 |
| 11 | 11_upl_dwh.png | SSMS : `sql/01_create_upl_dwh.sql` (dernière requête) | Base UPL_DWH créée, état ONLINE |
| 12 | 12_login_upl_etl.png | SSMS : rôles de upl_etl (sql/03_verifications.sql) | Login upl_etl et rôles, sans mot de passe |
| 13 | 13_test_tcp.png | VM : `./Scripts/test_network.sh` | Connectivité Ubuntu → Windows et port 1433 ouvert |
| 14 | 14_test_python_sqlserver.png | VM : `python Scripts/test_sqlserver.py` | Connexion Python → SQL Server réussie |

Bonus (hors consignes) : interface Airflow (http://localhost:8080) et `airflow_db` PostgreSQL.
