"""Teste la connexion Python -> SQL Server (UPL_DWH) avec pyodbc et ODBC Driver 18."""
import os
import sys
from pathlib import Path

import pyodbc
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

host = os.getenv("SQL_SERVER_HOST")
port = os.getenv("SQL_SERVER_PORT", "1433")
database = os.getenv("SQL_SERVER_DATABASE")
user = os.getenv("SQL_SERVER_USERNAME")

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={host},{port};"
    f"DATABASE={database};"
    f"UID={user};"
    f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
    "Encrypt=yes;"
    f"TrustServerCertificate={os.getenv('SQL_SERVER_TRUST_CERT', 'no')};"
    "Connection Timeout=30;"
)

print("========== TEST SQL SERVER ==========")
print(f"Serveur : {host}:{port} | Base : {database} | Login : {user}")

try:
    with pyodbc.connect(connection_string) as conn:
        cur = conn.cursor()
        cur.execute("SELECT @@SERVICENAME, DB_NAME(), SUSER_NAME(), @@VERSION")
        instance, db, login, version = cur.fetchone()
        print("[SUCCES] Connexion établie")
        print("Instance :", instance)
        print("Base     :", db)
        print("Login    :", login)
        print("Version  :", version.splitlines()[0])
except pyodbc.Error as e:
    print("[ECHEC] Connexion impossible")
    print(e)
    sys.exit(1)
