# FIT5225-Assignment 1

## 1. Introduction

The project is a FastAPI-based service by combining with prediction model "YOLO". It is used for plastic waste detection in the river. The application is containerized using Docker and deployed on a Kubernetes Cluster on Google Cloud Platform.

Deployed Application URL:

http://34.21.183.97:30065/                           // Image analysis with beautiful UI page

http://34.21.183.97:30065/docs	          // Upload your image which convert it to Base64

http://34.21.183.97:30065/api/predict      // The end point of predict function

http://34.21.183.97:30065/api/annotate  // The end point of annotate function

## 2.How to run the application in your computer?

### 2.1 Create project structure

Project Folder

├── Dockerfile

├── app

│  ├── main.py

│  ├── model.py

│  ├── schemas.py

│  ├── static                       # option

│  └── utils.py

├── model

│  └── best.onnx

└── requirements.txt

### 2.2 Operations in the terminal

$ cd <your project folder path>

$ pip install -r requirements.txt / pip3 install -r requirements.txt

$ uvicorn app.main:app --host 0.0.0.0 --port 8000

### 2.3 Test the service

1) Open the URL in the browser:

   http://127.0.0.1:8000

2. Expected output:

   Beautiful UI page

## 3. How to use the "Prediction" and "Annotate" API?

Step 1:

Convert an Image to Base64 format and mark down what you see

Step 2:

Open the URL in the browser:

http://34.21.183.97:30065/docs

Step 3:

Click "Try it out" button in the Predict/Annotate area, input an integer in the "uuid" and paste code from step 1 to the "image"

Step 4:

Click "Execute" button to get the result

## 4. Run the Docker container

Step 1: Input command line in the terminal

​	     $ docker run -p 8000:8000 yuchen-a1:latest

Step 2: Open URL in the browser

​	      http://127.0.0.1:8000

## 5. How to build your own image and push it to the GCP?

### 5.1 Prerequisites

-> GCP CLI

-> Docker Desktop

### 5.2 Operation in the terminal

$ gcloud auth login // Login your GCP account

$ gcloud auth configure-docker australia-southeast2-docker.pkg.dev // Choose your region

$ gcloud config set project fit5225-a1-yuchen-iac-arm // Select your project

$ docker build --platform linux/arm64 -t australia-southeast2-docker.pkg.dev/fit5225-a1-yuchen-iac-arm/fit5225-a1-yuchen-iac-arm/fit5225-a1-yuchen-iac-arm:v1 . // Build your docker image (arm arch, tag v1)

$ gcloud artifacts repositories create fit5225-a1-yuchen-iac-arm --repository-format=docker --location=australia-southeast2 --description="FIT5225 A1 Yuchen" // Create the repositories

$ docker push australia-southeast2-docker.pkg.dev/fit5225-a1-yuchen-iac-arm/fit5225-a1-yuchen-iac-arm/fit5225-a1-yuchen-iac-arm:v2 // Push docker image to GCP

$ gcloud artifacts repositories add-iam-policy-binding fit5225-a1-yuchen-iac-arm --location=australia-southeast2 --member="allUsers" --role="roles/artifactregistry.reader" // Public the docker image

## 6. How to create virtual machines and automated deployment of Kubernets?

The prerequisite is you have already install the Terraform and Ansible in your terminal of WSL or MacOS.

### 6.1 Using Terraform to deployment

Open your terminal on WSL or MacOS, input these command lines

$ cd <your terraform folder path>

$ terraform init    // Initialize the files

$ terraform fmt   // Format the files

$ terraform validate   // Check the files are validate or not

$ terraform plan   // Check the deployment plan

$ terraform apply   // Start creating the virtual machines as plan

### 6.2 Using Ansible to deployment

Open your terminal on WSL or MacOS, input these command lines

$ cd <your ansible folder path>

$ ansible -i inventory.ini all -m ping     // Check Ansible can connect to the server

$ ansible-playbook site.yml   // Start deploying Kubernets

$ ssh <username>@<external-ip> // Check you can connect to your master node or not

### 6.3 Install the "Flannel" network plugin

$ sudo kubeadm init --apiserver-advertise-address=<master><internal-ip> --pod-network-cidr=10.244.0.0/16 // Defines the range of virtual network IP addresses for Pods across the entire cluster; /16 is a specific requirement for configuring Flannel.

$ sudo kubeadm join <rest command line in the last one> // Add workers1 and worker2 to the cluster.

$ mkdir -p $HOME/.kube // Create a hidden folder named .kube

$ sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config // Copy the Kubernetes cluster's administrator configuration file to the .kube folder you just created, and rename it to config.

$ sudo chown $(id -u):$(id -g) $HOME/.kube/config // Change the owner and group of the config file you just copied to your current logged-in user.

$ kubectl get nodes // Check the node status; it is usually NotReady.

$ kubectl apply -f https://github.com/flannel-io/flannel/releases/latest/download/kube-flannel.yml // Install the Flannel network plugin

$ kubectl get pods -A // Check the running status of core components

$ kubectl get nodes // Checking the node status, there should be three nodes in the Ready state.

## 7. Kubernetes Deployment

### 7.1 Apply these files in the master node on GCP

$ cd <your kubernets folder>

$ kubectl apply -f deployment.yaml

$ kubectl apply -f service.yaml

### 7.2 Check the pods and service

$ kubectl get pods

$ kubectl get sec

## 8. Locust pressure test

Prerequisite is you have already install the locust plugin in your local computer

$ cd <your locust file path>

$ locust -f locust.py