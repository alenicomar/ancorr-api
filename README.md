# Getting environment ready

1. Install Minikube.
```Shell
sudo rpm -Uvh minikube-latest.x86_64.rpm
```
2. Prepare Minikube.
```Shell
minikube start
minikube addons enable registry
```
3. Verify Minikube.
```shell
minikube get nodes
```

Or run the script:
```Shell
./install_minikube.sh
```


