# Docker Full Stack Application

Aplicación web completa con frontend TypeScript/Node y backend Python/Flask, ambos ejecutándose en contenedores Docker separados.

## Arquitectura

```
┌─────────────────────────────────────────────────┐
│                  Usuario                         │
└──────────────────┬──────────────────────────────┘
                   │
                   ↓
┌──────────────────────────────────────────────────┐
│  Frontend (Node.js + TypeScript)                 │
│  Puerto: 3000                                     │
│  - Express Server                                 │
│  - Interfaz HTML/CSS/JS                          │
└──────────────────┬───────────────────────────────┘
                   │ HTTP Requests
                   ↓
┌──────────────────────────────────────────────────┐
│  Backend (Python + Flask)                        │
│  Puerto: 5000                                     │
│  - API REST                                       │
│  - Ambiente Virtual Python                       │
└──────────────────────────────────────────────────┘
```

## Stack Tecnológico

### Frontend
- **Node.js** 20 (última versión)
- **TypeScript** 5.3
- **Express** 4.18
- **Axios** para llamadas HTTP

### Backend
- **Python** 3.12 (última versión)
- **Flask** 3.0
- **Flask-CORS** para CORS
- **Ambiente Virtual** Python (venv)

### Infraestructura
- **Docker** para contenedores
- **Docker Compose** para orquestación
- **Makefile** para comandos simplificados

## Estructura del Proyecto

```
.
├── backend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── app.py
│   └── requirements.txt
├── frontend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── package.json
│   ├── tsconfig.json
│   ├── src/
│   │   └── server.ts
│   └── public/
│       └── index.html
├── docker-compose.yml
├── Makefile
└── README.md
```

## Requisitos Previos

- Docker instalado
- Docker Compose instalado
- Make instalado (viene por defecto en Linux/WSL)

## Instalación Rápida

```bash
# Clonar el repositorio
git clone <url-del-repo>
cd cladue-code-test

# Instalación completa (construir y levantar)
make install
```

La aplicación estará disponible en:
- **Frontend**: http://localhost:9000
- **Backend**: http://localhost:5000

## Comandos Disponibles

### Comandos Principales

```bash
make help              # Mostrar todos los comandos disponibles
make install           # Instalación inicial completa
make build             # Construir todas las imágenes Docker
make up                # Levantar todos los servicios
make down              # Bajar todos los servicios
make restart           # Reiniciar todos los servicios
make logs              # Ver logs de todos los servicios
make clean             # Limpiar todo (contenedores, imágenes, volúmenes)
make status            # Ver estado de los servicios
make health            # Verificar salud de los servicios
```

### Comandos del Backend

```bash
make backend           # Levantar solo el backend
make backend-build     # Construir solo la imagen del backend
make backend-logs      # Ver logs del backend
make backend-shell     # Acceder al shell del backend
make backend-restart   # Reiniciar solo el backend
```

### Comandos del Frontend

```bash
make frontend          # Levantar solo el frontend
make frontend-build    # Construir solo la imagen del frontend
make frontend-logs     # Ver logs del frontend
make frontend-shell    # Acceder al shell del frontend
make frontend-restart  # Reiniciar solo el frontend
```

### Modo Desarrollo

```bash
make dev               # Construir, levantar y ver logs en tiempo real
```

## Uso

### 1. Levantar la Aplicación

```bash
# Opción 1: Instalación completa
make install

# Opción 2: Solo levantar servicios
make up
```

### 2. Verificar que Todo Funciona

```bash
# Ver estado de los servicios
make status

# Verificar salud de los servicios
make health

# Ver logs en tiempo real
make logs
```

### 3. Acceder a la Aplicación

Abre tu navegador y ve a: http://localhost:9000

Deberías ver:
- Estado del frontend: TypeScript/Node
- Estado del backend: Conectado
- Un botón para obtener mensajes del backend

### 4. Probar los Endpoints

El backend expone los siguientes endpoints:

- `GET /health` - Verificar salud del backend
- `GET /api/message` - Obtener mensaje del backend

Puedes probarlos directamente:

```bash
# Endpoint de salud
curl http://localhost:5000/health

# Endpoint de mensaje
curl http://localhost:5000/api/message
```

### 5. Detener la Aplicación

```bash
# Detener servicios
make down

# Limpiar todo (contenedores, imágenes, volúmenes)
make clean
```

## Desarrollo

### Modificar el Backend

1. Edita los archivos en `backend/`
2. Reconstruye la imagen: `make backend-build`
3. Reinicia el servicio: `make backend-restart`

### Modificar el Frontend

1. Edita los archivos en `frontend/`
2. Reconstruye la imagen: `make frontend-build`
3. Reinicia el servicio: `make frontend-restart`

### Ver Logs en Tiempo Real

```bash
# Todos los servicios
make logs

# Solo backend
make backend-logs

# Solo frontend
make frontend-logs
```

### Acceder al Shell de los Contenedores

```bash
# Backend (Python)
make backend-shell

# Frontend (Node)
make frontend-shell
```

## Características Especiales

### Backend
- Ambiente virtual Python activado automáticamente
- Python 3.12 (última versión)
- Flask con soporte CORS
- Endpoints de salud y mensaje

### Frontend
- TypeScript compilado a JavaScript
- Server Express sirviendo contenido estático
- Comunicación HTTP con el backend
- Interfaz web moderna y responsiva

### Docker
- Contenedores aislados y reproducibles
- Red interna para comunicación entre servicios
- Volúmenes gestionados automáticamente
- Imágenes optimizadas con .dockerignore

## Solución de Problemas

### Los servicios no se levantan

```bash
# Ver logs para identificar errores
make logs

# Reconstruir sin cache
make build-no-cache
make up
```

### El frontend no se conecta al backend

1. Verifica que ambos servicios estén corriendo: `make status`
2. Verifica la salud: `make health`
3. Revisa los logs: `make logs`

### Puerto ya en uso

Si los puertos 9000 o 5000 están en uso:

1. Edita `docker-compose.yml`
2. Cambia los puertos (ej: "9001:3000" para usar puerto 9001)
3. Reconstruye: `make down && make up`

### Limpiar todo y empezar de nuevo

```bash
make clean
make install
```

## Notas para WSL

Esta aplicación funciona perfectamente en WSL (Windows Subsystem for Linux):

- Docker Desktop debe estar configurado para WSL 2
- Los comandos `make` funcionan nativamente
- Los puertos son accesibles desde Windows

## Licencia

Este es un proyecto de prueba y experimentación.
