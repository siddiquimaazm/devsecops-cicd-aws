#!/usr/bin/env bash
set -euo pipefail

IMAGE_URI="${1:-172644092717.dkr.ecr.ap-south-1.amazonaws.com/devsecops-cicd-aws:latest}"
REGION="${AWS_REGION:-ap-south-1}"
REGISTRY="${IMAGE_URI%%/*}"
CONTAINER_NAME="devsecops-app"
PORT_MAP="${PORT_MAP:-5000:5000}"

aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "$REGISTRY"
docker pull "$IMAGE_URI"

docker rm -f "$CONTAINER_NAME" 2>/dev/null || true
docker run -d --name "$CONTAINER_NAME" --restart unless-stopped -p "$PORT_MAP" "$IMAGE_URI"
docker ps --filter "name=$CONTAINER_NAME"
