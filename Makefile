.PHONY: help build up down start stop restart logs clean backend frontend backend-build frontend-build backend-logs frontend-logs backend-shell frontend-shell

# Variables
DOCKER_COMPOSE = docker-compose
BACKEND_CONTAINER = python-backend
FRONTEND_CONTAINER = node-frontend

# Colores para output
GREEN = \033[0;32m
YELLOW = \033[0;33m
RED = \033[0;31m
NC = \033[0m # No Color

help: ## Mostrar esta ayuda
	@echo "$(GREEN)Comandos disponibles:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-20s$(NC) %s\n", $$1, $$2}'

build: ## Construir todas las imágenes Docker
	@echo "$(GREEN)Construyendo todas las imágenes...$(NC)"
	$(DOCKER_COMPOSE) build

build-no-cache: ## Construir todas las imágenes sin usar cache
	@echo "$(GREEN)Construyendo todas las imágenes sin cache...$(NC)"
	$(DOCKER_COMPOSE) build --no-cache

up: ## Levantar todos los servicios
	@echo "$(GREEN)Levantando todos los servicios...$(NC)"
	$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)Servicios levantados correctamente!$(NC)"
	@echo "$(YELLOW)Frontend:$(NC) http://localhost:9000"
	@echo "$(YELLOW)Backend:$(NC)  http://localhost:5000"

down: ## Bajar todos los servicios
	@echo "$(RED)Bajando todos los servicios...$(NC)"
	$(DOCKER_COMPOSE) down

start: ## Iniciar servicios existentes
	@echo "$(GREEN)Iniciando servicios...$(NC)"
	$(DOCKER_COMPOSE) start

stop: ## Detener servicios sin eliminarlos
	@echo "$(YELLOW)Deteniendo servicios...$(NC)"
	$(DOCKER_COMPOSE) stop

restart: ## Reiniciar todos los servicios
	@echo "$(YELLOW)Reiniciando servicios...$(NC)"
	$(DOCKER_COMPOSE) restart

logs: ## Ver logs de todos los servicios
	$(DOCKER_COMPOSE) logs -f

clean: ## Limpiar contenedores, imágenes y volúmenes
	@echo "$(RED)Limpiando contenedores, imágenes y volúmenes...$(NC)"
	$(DOCKER_COMPOSE) down -v --rmi all
	@echo "$(GREEN)Limpieza completada!$(NC)"

# Backend específico
backend: ## Levantar solo el backend con logs
	@echo "$(GREEN)Levantando backend con logs en tiempo real...$(NC)"
	@echo "$(YELLOW)Backend disponible en:$(NC) http://localhost:5000"
	@echo "$(YELLOW)Presiona Ctrl+C para detener los logs (el servicio seguirá corriendo)$(NC)"
	@echo ""
	$(DOCKER_COMPOSE) up backend

backend-build: ## Construir solo la imagen del backend
	@echo "$(GREEN)Construyendo imagen del backend...$(NC)"
	$(DOCKER_COMPOSE) build backend

backend-logs: ## Ver logs del backend
	$(DOCKER_COMPOSE) logs -f backend

backend-shell: ## Acceder al shell del backend
	@echo "$(GREEN)Accediendo al shell del backend...$(NC)"
	docker exec -it $(BACKEND_CONTAINER) /bin/bash

backend-restart: ## Reiniciar solo el backend
	@echo "$(YELLOW)Reiniciando backend...$(NC)"
	$(DOCKER_COMPOSE) restart backend

# Frontend específico
frontend: ## Levantar solo el frontend con logs (requiere backend)
	@echo "$(GREEN)Levantando frontend con logs en tiempo real...$(NC)"
	@echo "$(YELLOW)Frontend disponible en:$(NC) http://localhost:9000"
	@echo "$(YELLOW)Presiona Ctrl+C para detener los logs (el servicio seguirá corriendo)$(NC)"
	@echo ""
	$(DOCKER_COMPOSE) up frontend

frontend-build: ## Construir solo la imagen del frontend
	@echo "$(GREEN)Construyendo imagen del frontend...$(NC)"
	$(DOCKER_COMPOSE) build frontend

frontend-logs: ## Ver logs del frontend
	$(DOCKER_COMPOSE) logs -f frontend

frontend-shell: ## Acceder al shell del frontend
	@echo "$(GREEN)Accediendo al shell del frontend...$(NC)"
	docker exec -it $(FRONTEND_CONTAINER) /bin/sh

frontend-restart: ## Reiniciar solo el frontend
	@echo "$(YELLOW)Reiniciando frontend...$(NC)"
	$(DOCKER_COMPOSE) restart frontend

# Comandos de desarrollo
dev: build up logs ## Construir y levantar todo en modo desarrollo con logs

status: ## Ver el estado de los servicios
	@echo "$(GREEN)Estado de los servicios:$(NC)"
	$(DOCKER_COMPOSE) ps

health: ## Verificar salud de los servicios
	@echo "$(GREEN)Verificando salud del backend...$(NC)"
	@curl -s http://localhost:5000/health | python3 -m json.tool || echo "$(RED)Backend no disponible$(NC)"
	@echo ""
	@echo "$(GREEN)Verificando salud del frontend...$(NC)"
	@curl -s http://localhost:9000/health | python3 -m json.tool || echo "$(RED)Frontend no disponible$(NC)"

# Instalación y setup inicial
install: build up ## Instalación inicial completa
	@echo "$(GREEN)==================================$(NC)"
	@echo "$(GREEN)Instalación completada!$(NC)"
	@echo "$(GREEN)==================================$(NC)"
	@echo "$(YELLOW)Frontend:$(NC) http://localhost:9000"
	@echo "$(YELLOW)Backend:$(NC)  http://localhost:5000/health"
	@echo ""
	@echo "$(YELLOW)Usa 'make help' para ver todos los comandos disponibles$(NC)"
