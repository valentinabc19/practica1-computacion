# Práctica 1 - Despliegue de aplicacion web simple en Linux

Esta práctica consiste en el despliegue de una aplicación web en un entorno Linux (Ubuntu) aprovisionado mediante Vagrant. La aplicación muestra un Top 10 Musical de Spotify y fue construida con Python + Flask, siguiendo una arquitectura de servidor web real con rutas, templates HTML y un servicio systemd para mantenerla activa de forma persistente.
**Materia:** Computación en la Nube 

## Estructura del proyecto

```
spotify-app/
├── app.py                 # Servidor Flask (rutas /, /health, /info)
├── setup.sh               # Script de instalación (Punto 5)
├── spotifyapp.service     # Servicio systemd (Punto 8)
└── templates/
    ├── index.html         # Página principal (Top Charts)
    └── info.html          # Página de info del servidor
```