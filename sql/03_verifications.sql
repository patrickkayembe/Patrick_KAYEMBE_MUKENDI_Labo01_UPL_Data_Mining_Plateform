-- LAB-01 : vérifications (aucun mot de passe affiché)

-- Instance et mode d'authentification (0 = mixte SQL + Windows)
SELECT @@SERVERNAME AS serveur,
       @@SERVICENAME AS instance,
       SERVERPROPERTY('IsIntegratedSecurityOnly') AS windows_uniquement;

-- Port TCP réellement utilisé
EXEC xp_readerrorlog 0, 1, N'listening on';

-- État de la base
SELECT name, state_desc FROM sys.databases WHERE name = 'UPL_DWH';

-- Login upl_etl
SELECT name, type_desc, is_disabled, default_database_name
FROM sys.sql_logins WHERE name = 'upl_etl';

-- Rôles de upl_etl dans UPL_DWH
USE UPL_DWH;
SELECT dp.name AS utilisateur, r.name AS role
FROM sys.database_role_members rm
JOIN sys.database_principals r  ON rm.role_principal_id  = r.principal_id
JOIN sys.database_principals dp ON rm.member_principal_id = dp.principal_id
WHERE dp.name = 'upl_etl';
