connect to cluster: az aks get-credentials --resource-group rg-aks-lab --name aks-quickcart
Login to acr: az acr login --name acrquickcartpn
Build Image: docker build -t acrquickcartpn.azurecr.io/quickcart-web:1.0 .
push to ACR: docker push acrquickcartpn.azurecr.io/quickcart-web:1.0

====
Install the controller (one manifest from the official project):
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.12.1/deploy/static/provider/cloud/deploy.yaml
```
**Required on AKS** — tell the Azure Load Balancer how to health-check NGINX (without this, the public IP may not respond):
```bash
kubectl annotate service ingress-nginx-controller -n ingress-nginx \
  service.beta.kubernetes.io/azure-load-balancer-health-probe-request-path=/healthz
```
Wait for the public IP:
kubectl get pods -n ingress-nginx

====

Step 1 — Install cert-manager
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.17.2/cert-manager.yaml
Step 2 — Create the ClusterIssuer using yaml
kubectl get pods -n cert-manager   