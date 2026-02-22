#!/bin/bash

# =============================================================
#  Script de instalación - Práctica 1: Servidor Web en Linux
# =============================================================

echo "=========================================="
echo "  Instalando dependencias del proyecto..."
echo "=========================================="

# Actualizar repositorios
sudo apt-get update -y

# -------------------------------------------
# Punto 5a: Instalar paquetes para app web
# (Python + Flask)
# -------------------------------------------
echo "[1/4] Instalando Python3 y pip..."
sudo apt-get install -y pkg-config python3-dev default-libmysqlclient-dev build-essential

echo "[2/4] Instalando Flask y dependencias Python..."
pip3 install flask flask-mysqldb python-dotenv

# -------------------------------------------
# Punto 5b: Instalar motor de base de datos
# (MySQL / MariaDB)
# -------------------------------------------
echo "[3/4] Instalando MariaDB..."
sudo apt-get install -y mariadb-server mariadb-client

echo "[4/4] Iniciando y habilitando MariaDB..."
sudo systemctl start mariadb
sudo systemctl enable mariadb

echo ""
echo "=========================================="
echo "   Instalación completada exitosamente"
echo "=========================================="
