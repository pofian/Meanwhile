STACK = meanwhile
COMPOSE_FILE = docker-compose.yml
STACK_FILE = docker-stack.yml

COMMUNITY_IMAGE = meanwhile-community:dev
CONTENT_IMAGE = meanwhile-content:dev
FRONTEND_IMAGE = meanwhile-frontend:dev

SERVICES = community-service content-service frontend keycloak postgres

.PHONY: help build up down restart status ps logs network

help:
	@echo "Meanwhile - Docker commands"
	@echo "make build       - Build Docker images"
	@echo "make up          - Build and deploy in Swarm"
	@echo "make down        - Stop and remove the stack"
	@echo "make restart     - Restart all services"
	@echo "make status      - Show service status"
	@echo "make ps          - Show Swarm tasks"
	@echo "make logs        - Show service logs"
	@echo "make network     - Show Swarm network"

build:
	docker build -f community-service/Dockerfile -t $(COMMUNITY_IMAGE) .
	docker build -f content-service/Dockerfile -t $(CONTENT_IMAGE) .
	docker build -f frontend/Dockerfile -t $(FRONTEND_IMAGE) .

up: build
	docker stack deploy -c $(STACK_FILE) --resolve-image never $(STACK)
	@for service in $(SERVICES); do \
		docker service update --force $(STACK)_$$service; \
	done

down:
	docker stack rm $(STACK)

restart:
	@for service in $(SERVICES); do \
		docker service update --force $(STACK)_$$service; \
	done

status:
	docker stack services $(STACK)

ps:
	docker stack ps $(STACK)

logs:
	docker service logs --tail 100 -f $(STACK)_$(SERVICE)

network:
	docker network inspect $(STACK)_meanwhile-network