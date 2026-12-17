#!/usr/bin/env bash
# Tests de connectivité Ubuntu (VM) -> Windows (hôte)
HOST_WIN=${1:-10.0.2.2}
echo "===== Adresses réseau Ubuntu ====="
ip -4 addr show | grep inet
echo "===== Passerelle par défaut ====="
ip route | grep default
echo "===== Ping vers Windows ($HOST_WIN) ====="
ping -c 3 "$HOST_WIN"
echo "===== Port SQL Server 1433 ====="
nc -zv "$HOST_WIN" 1433
