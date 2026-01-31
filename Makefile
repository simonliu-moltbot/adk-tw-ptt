IMAGE_NAME := adk-tw-ptt

.PHONY: build run dev test

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -it -p 8000:8000 --env-file .env $(IMAGE_NAME)

dev:
	# Local development with reload
	# Assumes you are in the virtual environment
	adk web adk_tw_ptt --port 8000 --reload

cli:
	python -m adk_tw_ptt.main
