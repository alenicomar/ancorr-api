#!/bin/sh

echo "Installing minikube..."

if sudo rpm -Uvh packages/minikube-latest.x86_64.rpm; then
  echo "Minikube installed."
else
  echo "Could not install minikube."
  exit 1
fi

echo "Configuring minikube..."
if minikube start && minikube addons enable registry; then
  echo "Minikube configured."
  alias kubectl="minikube kubectl --"
else
  echo "Could not configure minikube."
  exit 1
fi

echo "Verifying minikube..."
if kubectl get nodes >/dev/null; then
  echo "Minikube is ready to use!"
else
  echo "Could not install or configure minikube correctly :(."
  exit 2
fi

echo "Applying PostgreSQL manifests..."
kubectl apply -f ./apps/legacy-db/deployment/
echo "PostgreSQL manifests applied:"
kubectl get pods
kubectl get pvc

echo "Setting Ancorr API environment variables..."
eval "$(minikube -p minikube docker-env)"
echo "Environment variables:"
minikube -p minikube docker-env

echo "Building Ancorr API Docker image..."
if docker build -t localhost:5000/ancorr-api:v1 ./apps/ancorr-api; then
  echo "Docker image built."
else
  echo "Docker image couldn't be built."
  exit 1
if

echo "Applying Ancorr API manifests..."
kubectl apply -f ./apps/ancorr-api/deployment/
echo "Ancorr API manifests applied:"
kubectl get pods
kubectl get pvc
