-- LAB-01 : login ETL et permissions prévues
-- Remplacer <MOT_DE_PASSE> avant exécution. Ne jamais publier le mot de passe réel.
IF SUSER_ID('upl_etl') IS NULL
    CREATE LOGIN upl_etl
    WITH PASSWORD = '<MOT_DE_PASSE>',
         CHECK_POLICY = OFF,
         DEFAULT_DATABASE = UPL_DWH;
GO

USE UPL_DWH;
GO
IF USER_ID('upl_etl') IS NULL
    CREATE USER upl_etl FOR LOGIN upl_etl;
ALTER ROLE db_datareader ADD MEMBER upl_etl;  -- lecture des données
ALTER ROLE db_datawriter ADD MEMBER upl_etl;  -- chargement des données (ETL)
ALTER ROLE db_ddladmin   ADD MEMBER upl_etl;  -- création des tables (dimensions, faits)
GO
