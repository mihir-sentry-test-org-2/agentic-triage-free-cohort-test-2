.PHONY: install run errors stop

install:
	pip install -r requirements.txt

run:
	flask --app main run --port 8001 &
	@sleep 3
	@echo "Server running on http://localhost:8001"

errors:
	curl -sv http://localhost:8001/divide 2>&1 || true
	curl -sv http://localhost:8001/users/999 2>&1 || true
	curl -sv http://localhost:8001/parse 2>&1 || true
	@echo "\nAll error endpoints hit. Waiting for Sentry to flush..."
	@sleep 5

stop:
	@pkill -f "flask --app main run" || true
	@echo "Server stopped."

trigger: run errors stop
