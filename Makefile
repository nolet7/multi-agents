SHELL := /bin/bash

.PHONY: up down test lint helm-lint helm-template kustomize-dev kustomize-stage kustomize-prod package tree

up:
	docker compose up --build

down:
	docker compose down -v

test:
	python -m pytest -q

lint:
	python -m compileall apps agents mcp-gateway mcp-servers tests

helm-lint:
	helm lint infra/helm/sre-copilot-platform

helm-template:
	helm template sre-copilot infra/helm/sre-copilot-platform -f infra/helm/sre-copilot-platform/values-prod.yaml

kustomize-dev:
	kubectl kustomize infra/kustomize/overlays/dev

kustomize-stage:
	kubectl kustomize infra/kustomize/overlays/stage

kustomize-prod:
	kubectl kustomize infra/kustomize/overlays/prod

package:
	zip -r sre-copilot-mcp-platform-enterprise-gitops.zip . -x "*.git*" "node_modules/*" ".venv/*"

tree:
	find . -maxdepth 5 -type f | sort
