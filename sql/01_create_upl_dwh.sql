-- LAB-01 : création de la base de l'entrepôt
-- Instance : .\SQLEXPRESS01 (écoute sur TCP 1433)
IF DB_ID('UPL_DWH') IS NULL
    CREATE DATABASE UPL_DWH;
GO

SELECT name, state_desc, recovery_model_desc, create_date
FROM sys.databases
WHERE name = 'UPL_DWH';
GO
