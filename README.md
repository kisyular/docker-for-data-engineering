# DOCKER

## Table of Contents

- [DOCKER](#docker)
  - [Table of Contents](#table-of-contents)
  - [WHAT IS DOCKER?](#what-is-docker)
    - [The Problem Docker Solves](#the-problem-docker-solves)
    - [How Docker Solves It](#how-docker-solves-it)
  - [WHY DO WE USE DOCKER?](#why-do-we-use-docker)
    - [1. **Consistency Across Environments**](#1-consistency-across-environments)
    - [2. **Isolation**](#2-isolation)
    - [3. **Rapid Deployment**](#3-rapid-deployment)
    - [4. **Resource Efficiency**](#4-resource-efficiency)
    - [5. **Easy Scaling**](#5-easy-scaling)
    - [6. **Version Control for Infrastructure**](#6-version-control-for-infrastructure)
  - [DOCKER VS VIRTUAL MACHINES](#docker-vs-virtual-machines)
    - [Architecture Comparison](#architecture-comparison)
    - [Key Differences](#key-differences)
    - [When to Use What?](#when-to-use-what)
  - [DOCKER COMPONENTS](#docker-components)
    - [1. **Docker Client**](#1-docker-client)
    - [2. **Docker Daemon (dockerd)**](#2-docker-daemon-dockerd)
    - [3. **Docker Images**](#3-docker-images)
    - [4. **Docker Containers**](#4-docker-containers)
    - [5. **Docker Registry**](#5-docker-registry)
    - [6. **Docker Volumes**](#6-docker-volumes)
    - [7. **Docker Networks**](#7-docker-networks)
  - [DOCKER INSTALLATION](#docker-installation)
    - [macOS Installation](#macos-installation)
      - [Method 1: Docker Desktop (Recommended)](#method-1-docker-desktop-recommended)
      - [Method 2: Homebrew](#method-2-homebrew)
    - [Linux Installation (Ubuntu/Debian)](#linux-installation-ubuntudebian)
    - [Windows Installation](#windows-installation)
    - [Verify Installation](#verify-installation)
  - [DOCKER COMMANDS](#docker-commands)
    - [Essential Commands Overview](#essential-commands-overview)
    - [1. Container Commands](#1-container-commands)
      - [`docker run` - Create and Start Container](#docker-run---create-and-start-container)
      - [`docker ps` - List Containers](#docker-ps---list-containers)
      - [`docker start/stop/restart`](#docker-startstoprestart)
      - [`docker rm` - Remove Containers](#docker-rm---remove-containers)
      - [`docker logs` - View Container Logs](#docker-logs---view-container-logs)
      - [`docker exec` - Execute Commands in Running Container](#docker-exec---execute-commands-in-running-container)
      - [`docker inspect` - Detailed Information](#docker-inspect---detailed-information)
      - [`docker stats` - Resource Usage](#docker-stats---resource-usage)
    - [2. Image Commands](#2-image-commands)
      - [`docker images` - List Images](#docker-images---list-images)
      - [`docker pull` - Download Image](#docker-pull---download-image)
      - [`docker build` - Build Image](#docker-build---build-image)
      - [`docker rmi` - Remove Images](#docker-rmi---remove-images)
      - [`docker tag` - Tag Image](#docker-tag---tag-image)
      - [`docker push` - Upload Image](#docker-push---upload-image)
    - [3. System Commands](#3-system-commands)
    - [4. Volume Commands](#4-volume-commands)
    - [5. Network Commands](#5-network-commands)
    - [Quick Reference Cheat Sheet](#quick-reference-cheat-sheet)
  - [DOCKERFILE](#dockerfile)
    - [Basic Structure](#basic-structure)
    - [Dockerfile Instructions](#dockerfile-instructions)
      - [1. `FROM` - Base Image](#1-from---base-image)
      - [2. `WORKDIR` - Set Working Directory](#2-workdir---set-working-directory)
      - [3. `COPY` - Copy Files](#3-copy---copy-files)
      - [4. `ADD` - Copy Files (with extras)](#4-add---copy-files-with-extras)
      - [5. `RUN` - Execute Commands](#5-run---execute-commands)
      - [6. `CMD` - Default Command](#6-cmd---default-command)
      - [7. `ENTRYPOINT` - Container Executable](#7-entrypoint---container-executable)
      - [8. `ENV` - Environment Variables](#8-env---environment-variables)
      - [9. `ARG` - Build Arguments](#9-arg---build-arguments)
      - [10. `EXPOSE` - Document Ports](#10-expose---document-ports)
      - [11. `VOLUME` - Define Mount Points](#11-volume---define-mount-points)
      - [12. `USER` - Set User](#12-user---set-user)
      - [13. `LABEL` - Add Metadata](#13-label---add-metadata)
    - [Complete Examples](#complete-examples)
      - [Example 1: Python Flask Application](#example-1-python-flask-application)
      - [Example 2: Node.js Application](#example-2-nodejs-application)
      - [Example 3: Multi-Stage Build (Go Application)](#example-3-multi-stage-build-go-application)
      - [Example 4: Static Website (Nginx)](#example-4-static-website-nginx)
    - [Layer Caching and Optimization](#layer-caching-and-optimization)
    - [.dockerignore File](#dockerignore-file)
    - [Building Images](#building-images)
  - [DOCKER IMAGES](#docker-images)
    - [Understanding Image Layers](#understanding-image-layers)
    - [Image Naming Convention](#image-naming-convention)
    - [Viewing Image Details](#viewing-image-details)
    - [Image Layers in Action](#image-layers-in-action)
    - [Layer Caching Example](#layer-caching-example)
    - [Image Size Optimization](#image-size-optimization)
      - [1. Use Slim/Alpine Variants](#1-use-slimalpine-variants)
      - [2. Combine RUN Commands](#2-combine-run-commands)
      - [3. Multi-Stage Builds](#3-multi-stage-builds)
      - [4. Use .dockerignore](#4-use-dockerignore)
    - [Image Commands Deep Dive](#image-commands-deep-dive)
      - [Pulling Images](#pulling-images)
      - [Building Images In Detail](#building-images-in-detail)
      - [Tagging Images](#tagging-images)
      - [Pushing Images](#pushing-images)
      - [Saving and Loading Images](#saving-and-loading-images)
      - [Removing Images](#removing-images)
    - [Image Inspection](#image-inspection)
    - [Practical Examples](#practical-examples)
      - [Example 1: Creating Custom Python Image](#example-1-creating-custom-python-image)
      - [Example 2: Optimized Node.js Image](#example-2-optimized-nodejs-image)
  - [DOCKER CONTAINERS](#docker-containers)
    - [Container Lifecycle](#container-lifecycle)
    - [Container vs Image](#container-vs-image)
    - [Running Containers](#running-containers)
      - [Basic Run](#basic-run)
      - [Port Mapping](#port-mapping)
      - [Environment Variables](#environment-variables)
      - [Volume Mounts](#volume-mounts)
    - [Managing Containers](#managing-containers)
      - [Listing Containers](#listing-containers)
      - [Starting/Stopping](#startingstopping)
      - [Removing Containers](#removing-containers)
    - [Interacting with Containers](#interacting-with-containers)
      - [Executing Commands](#executing-commands)
      - [Viewing Logs](#viewing-logs)
      - [Copying Files](#copying-files)
      - [Inspecting Containers](#inspecting-containers)
      - [Resource Monitoring](#resource-monitoring)
    - [Container Networking](#container-networking)
      - [Container Communication](#container-communication)
      - [Network Modes](#network-modes)
    - [Health Checks](#health-checks)
    - [Container Resource Limits](#container-resource-limits)
    - [Practical Examples in Containers](#practical-examples-in-containers)
      - [Example 1: Development Environment](#example-1-development-environment)
      - [Example 2: Debugging Container](#example-2-debugging-container)
  - [DOCKER VOLUMES](#docker-volumes)
    - [Why Volumes?](#why-volumes)
    - [Types of Storage](#types-of-storage)
    - [Named Volumes](#named-volumes)
      - [Creating Volumes](#creating-volumes)
      - [Using Volumes](#using-volumes)
      - [Volume Details](#volume-details)
    - [Bind Mounts](#bind-mounts)
    - [tmpfs Mounts (Linux Only)](#tmpfs-mounts-linux-only)
    - [Volume Commands](#volume-commands)
    - [Volumes vs Bind Mounts](#volumes-vs-bind-mounts)
    - [Practical Examples in Data Persistence](#practical-examples-in-data-persistence)
      - [Example 1: Database with Persistent Data](#example-1-database-with-persistent-data)
      - [Example 2: Development with Live Reload](#example-2-development-with-live-reload)
      - [Example 3: Sharing Volumes Between Containers](#example-3-sharing-volumes-between-containers)
      - [Example 4: Backup and Restore](#example-4-backup-and-restore)
      - [Example 5: Named Volume with Options](#example-5-named-volume-with-options)
  - [DOCKER PORTS](#docker-ports)
    - [Understanding Port Mapping](#understanding-port-mapping)
    - [Port Mapping Syntax](#port-mapping-syntax)
    - [Basic Port Mapping](#basic-port-mapping)
    - [Specific Interface Binding](#specific-interface-binding)
    - [Protocol Specification](#protocol-specification)
    - [Port Commands](#port-commands)
    - [EXPOSE in Dockerfile](#expose-in-dockerfile)
    - [Practical Examples in Port Mapping](#practical-examples-in-port-mapping)
      - [Example 1: Web Server](#example-1-web-server)
      - [Example 2: Multiple Web Servers](#example-2-multiple-web-servers)
      - [Example 3: Database](#example-3-database)
      - [Example 4: Full Stack Application](#example-4-full-stack-application)
    - [Common Port Conflicts](#common-port-conflicts)
    - [Port Security Considerations](#port-security-considerations)
  - [DOCKER COMPOSE](#docker-compose)
    - [Why Docker Compose?](#why-docker-compose)
    - [Docker Compose File Structure](#docker-compose-file-structure)
    - [Basic Example](#basic-example)
    - [Building Custom Images](#building-custom-images)
    - [Environment Variables Setting](#environment-variables-setting)
    - [Volumes in Compose](#volumes-in-compose)
    - [Networks in Compose](#networks-in-compose)
    - [Depends On](#depends-on)
    - [Complete Example: Full Stack App](#complete-example-full-stack-app)
    - [Docker Compose Commands](#docker-compose-commands)
    - [Override Files](#override-files)
    - [Best Practices](#best-practices)
  - [DOCKER NETWORKS](#docker-networks)
    - [Network Types](#network-types)
    - [Default Bridge Network](#default-bridge-network)
    - [Custom Bridge Networks](#custom-bridge-networks)
    - [Network Commands](#network-commands)
    - [Container Communication in Networks](#container-communication-in-networks)
      - [Same Network](#same-network)
      - [Multiple Networks](#multiple-networks)
    - [Host Network](#host-network)
    - [None Network](#none-network)
    - [Network Aliases](#network-aliases)
    - [DNS Resolution](#dns-resolution)
    - [Network Inspection](#network-inspection)
    - [Practical Examples in Networking](#practical-examples-in-networking)
      - [Example 1: Three-Tier Application](#example-1-three-tier-application)
      - [Example 2: Microservices](#example-2-microservices)
      - [Example 3: Docker Compose with Networks](#example-3-docker-compose-with-networks)
  - [DOCKER REGISTRY](#docker-registry)
    - [Docker Hub](#docker-hub)
    - [Tagging for Registries](#tagging-for-registries)
    - [Push to Docker Hub](#push-to-docker-hub)
    - [Private Docker Registry](#private-docker-registry)
    - [Private Registry with Authentication](#private-registry-with-authentication)
    - [Cloud Registries](#cloud-registries)
      - [AWS ECR (Elastic Container Registry)](#aws-ecr-elastic-container-registry)
      - [Google GCR (Google Container Registry)](#google-gcr-google-container-registry)
      - [Azure ACR (Azure Container Registry)](#azure-acr-azure-container-registry)
  - [BEST PRACTICES](#best-practices-1)
    - [1. Dockerfile Best Practices](#1-dockerfile-best-practices)
      - [Use Official Base Images](#use-official-base-images)
      - [Use Specific Tags](#use-specific-tags)
      - [Minimize Layers](#minimize-layers)
      - [Order Instructions Properly](#order-instructions-properly)
      - [Use .dockerignore](#use-dockerignore)
      - [Use Multi-Stage Builds](#use-multi-stage-builds)
      - [Run as Non-Root User](#run-as-non-root-user)
      - [Use COPY Instead of ADD](#use-copy-instead-of-add)
    - [2. Security Best Practices](#2-security-best-practices)
      - [Scan Images for Vulnerabilities](#scan-images-for-vulnerabilities)
      - [Don't Store Secrets in Images](#dont-store-secrets-in-images)
      - [Use Read-Only Filesystems](#use-read-only-filesystems)
      - [Limit Container Resources](#limit-container-resources)
      - [Use Health Checks](#use-health-checks)
    - [3. Performance Best Practices](#3-performance-best-practices)
      - [Use Alpine Images](#use-alpine-images)
      - [Leverage Build Cache](#leverage-build-cache)
      - [Use .dockerignore to Exclude Unnecessary Files](#use-dockerignore-to-exclude-unnecessary-files)
      - [Clean Up in Same Layer](#clean-up-in-same-layer)
    - [4. Container Best Practices](#4-container-best-practices)
      - [One Process Per Container](#one-process-per-container)
      - [Use Volumes for Persistent Data](#use-volumes-for-persistent-data)
      - [Always Use Restart Policies](#always-use-restart-policies)
      - [Name Your Containers](#name-your-containers)
    - [5. Docker Compose Best Practices](#5-docker-compose-best-practices)
    - [6. Production Deployment](#6-production-deployment)
      - [Use Docker Swarm or Kubernetes](#use-docker-swarm-or-kubernetes)
      - [Implement Logging](#implement-logging)
      - [Monitor Resources](#monitor-resources)
      - [CI/CD Pipeline](#cicd-pipeline)
  - [ADVANCED TOPICS](#advanced-topics)
    - [Docker Build Kit](#docker-build-kit)
    - [Multi-Platform Builds](#multi-platform-builds)
    - [Docker Init (New!)](#docker-init-new)
  - [QUICK REFERENCE](#quick-reference)
    - [Essential Commands](#essential-commands)
    - [Common Patterns](#common-patterns)

---

## WHAT IS DOCKER?

**Docker** is an open-source platform that automates the deployment, scaling, and management of applications using **containerization**. Think of it as a shipping container for your software - just like physical shipping containers standardize how goods are transported, Docker containers standardize how applications are packaged and run.

### The Problem Docker Solves

Before Docker, developers often faced the infamous **"It works on my machine"** problem:

```string
Developer's Machine [OK]  →  Testing Server [FAIL]  →  Production Server [FAIL]
```

This happened because:

- Different operating systems
- Different software versions
- Different configurations
- Missing dependencies

### How Docker Solves It

Docker packages your application with **everything it needs** to run:

- Code
- Runtime (Node.js, Python, Java, etc.)
- System tools
- Libraries
- Settings

```file
┌─────────────────────────────────────┐
│         Docker Container            │
│  ┌───────────────────────────────┐  │
│  │     Your Application          │  │
│  ├───────────────────────────────┤  │
│  │     Dependencies & Libraries  │  │
│  ├───────────────────────────────┤  │
│  │     Runtime (Node, Python)    │  │
│  ├───────────────────────────────┤  │
│  │     OS Libraries              │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
         Runs anywhere!
```

---

## WHY DO WE USE DOCKER?

### 1. **Consistency Across Environments**

Docker ensures your app runs the same everywhere:

```bash
# Same container works everywhere
Developer Laptop  [OK]
Staging Server    [OK]
Production        [OK]
Colleague's PC    [OK]
```

### 2. **Isolation**

Each container runs in isolation - no conflicts!

```string
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  Python 3.8  │  │  Python 3.11 │  │   Node.js    │
│  Container   │  │  Container   │  │  Container   │
└──────────────┘  └──────────────┘  └──────────────┘
     Same machine - No conflicts!
```

### 3. **Rapid Deployment**

```bash
# Traditional deployment
- Install OS
- Configure server
- Install dependencies
- Deploy code
- Configure environment
Time: Hours/Days

# Docker deployment
docker run myapp
Time: Seconds
```

### 4. **Resource Efficiency**

Docker containers share the host OS kernel, making them lightweight:

```string
Virtual Machines        vs        Docker Containers
┌─────────────────┐              ┌─────────────────┐
│   App A         │              │   App A         │
│ ┌─────────────┐ │              ├─────────────────┤
│ │   OS        │ │              │   App B         │
│ └─────────────┘ │              ├─────────────────┤
├─────────────────┤              │   App C         │
│   App B         │              ├─────────────────┤
│ ┌─────────────┐ │              │  Docker Engine  │
│ │   OS        │ │              ├─────────────────┤
│ └─────────────┘ │              │   Host OS       │
├─────────────────┤              └─────────────────┘
│   Hypervisor    │              
├─────────────────┤              Lighter & Faster!
│   Host OS       │              
└─────────────────┘              
```

### 5. **Easy Scaling**

```bash
# Need more instances?
docker-compose up --scale web=5

# Now you have 5 copies running!
```

### 6. **Version Control for Infrastructure**

Your entire infrastructure is defined in code:

```dockerfile
# Dockerfile = Recipe for your environment
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

---

## DOCKER VS VIRTUAL MACHINES

Understanding the difference is crucial:

### Architecture Comparison

```string
┌─────────────────────────────────────────────────────────────────┐
│                    VIRTUAL MACHINES                             │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   App A      │  │   App B      │  │   App C      │          │
│  ├──────────────┤  ├──────────────┤  ├──────────────┤          │
│  │   Bins/Libs  │  │   Bins/Libs  │  │   Bins/Libs  │          │
│  ├──────────────┤  ├──────────────┤  ├──────────────┤          │
│  │  Guest OS    │  │  Guest OS    │  │  Guest OS    │          │
│  │   (Ubuntu)   │  │   (CentOS)   │  │  (Windows)   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ────────────────────────────────────────────────────           │
│                    Hypervisor (VMware, VirtualBox)              │
│  ────────────────────────────────────────────────────           │
│                    Host Operating System                        │
│  ────────────────────────────────────────────────────           │
│                    Physical Hardware                            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    DOCKER CONTAINERS                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   App A      │  │   App B      │  │   App C      │          │
│  ├──────────────┤  ├──────────────┤  ├──────────────┤          │
│  │   Bins/Libs  │  │   Bins/Libs  │  │   Bins/Libs  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ────────────────────────────────────────────────────           │
│                    Docker Engine                                │
│  ────────────────────────────────────────────────────           │
│                    Host Operating System                        │
│  ────────────────────────────────────────────────────           │
│                    Physical Hardware                            │
└─────────────────────────────────────────────────────────────────┘
```

### Key Differences

| Feature | Virtual Machines | Docker Containers |
| --------- | ----------------- | ------------------- |
| **OS** | Each VM runs a complete OS | Share host OS kernel |
| **Size** | Gigabytes (GBs) | Megabytes (MBs) |
| **Startup** | Minutes | Seconds |
| **Performance** | Limited by hypervisor | Near-native performance |
| **Isolation** | Complete isolation | Process-level isolation |
| **Resource Usage** | Heavy | Lightweight |
| **Portability** | Less portable | Highly portable |

### When to Use What?

**Use Virtual Machines when:**

- You need complete OS isolation
- Running different OS types (Windows + Linux)
- Maximum security isolation is critical
- Legacy applications with specific OS requirements

**Use Docker when:**

- You need lightweight, fast deployment
- Running microservices
- CI/CD pipelines
- Development environments
- Cloud-native applications

---

## DOCKER COMPONENTS

Docker has several core components that work together:

```string
┌───────────────────────────────────────────────────────────┐
│                    DOCKER ARCHITECTURE                     │
└───────────────────────────────────────────────────────────┘

    ┌─────────────────────────────────────────────┐
    │          DOCKER CLIENT (CLI)                │
    │   $ docker run, pull, build, push...        │
    └────────────────┬────────────────────────────┘
                     │ REST API
                     ▼
    ┌─────────────────────────────────────────────┐
    │          DOCKER DAEMON (dockerd)            │
    │  • Builds images                            │
    │  • Runs containers                          │
    │  • Manages networks, volumes                │
    └────────────┬──────────────┬─────────────────┘
                 │              │
        ┌────────▼───────┐   ┌──▼──────────────┐
        │   CONTAINERS   │   │    IMAGES       │
        └────────┬───────┘   └──┬──────────────┘
                 │              │
                 └──────┬───────┘
                        │
            ┌───────────▼──────────────┐
            │    DOCKER REGISTRY       │
            │    (Docker Hub)          │
            └──────────────────────────┘
```

### 1. **Docker Client**

The command-line interface you interact with:

```bash
# You type commands here
docker run nginx
docker ps
docker build -t myapp .
```

### 2. **Docker Daemon (dockerd)**

The background service that does the heavy lifting:

- Listens for Docker API requests
- Manages Docker objects (images, containers, networks, volumes)
- Communicates with other daemons

### 3. **Docker Images**

Read-only templates with instructions for creating containers:

```string
┌─────────────────────────────┐
│      Docker Image           │
│  (Blueprint/Template)       │
│                             │
│  • nginx:latest             │
│  • python:3.11              │
│  • myapp:v1.0               │
└─────────────────────────────┘
        │
        │ docker run
        ▼
┌─────────────────────────────┐
│   Running Container         │
│   (Live Instance)           │
└─────────────────────────────┘
```

**Key Concepts:**

- Images are built from `Dockerfile`
- Images are **immutable** (don't change)
- Images are made of **layers** (more on this later)

### 4. **Docker Containers**

Running instances of images:

```bash
# One image can create multiple containers
docker run -d nginx  # Container 1
docker run -d nginx  # Container 2
docker run -d nginx  # Container 3
```

```string
                 ┌───────────────┐
                 │
         nginx Image (Blueprint)
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
Container 1  Container 2  Container 3
(Port 8001)  (Port 8002)  (Port 8003)
```

### 5. **Docker Registry**

A storage and distribution system for Docker images:

- **Docker Hub** (default public registry)
- **Private registries** (AWS ECR, Google GCR, Azure ACR)
- **Self-hosted registries**

```bash
# Pull image from Docker Hub
docker pull nginx

# Push your image to Docker Hub
docker push username/myapp:v1.0
```

### 6. **Docker Volumes**

Persistent data storage:

```string
┌──────────────────┐
│   Container      │
│   (Temporary)    │ ────┐
└──────────────────┘     │
                         │ Mount
┌──────────────────┐     │
│   Container      │     │
│   (Temporary)    │ ────┤
└──────────────────┘     │
                         ▼
                  ┌──────────────┐
                  │   Volume     │
                  │  (Permanent) │
                  └──────────────┘
```

### 7. **Docker Networks**

Allow containers to communicate:

```bash
# Containers on same network can talk
docker network create mynetwork
docker run --network mynetwork db
docker run --network mynetwork web
```

---

## DOCKER INSTALLATION

### macOS Installation

#### Method 1: Docker Desktop (Recommended)

1. Download Docker Desktop from [docker.com](https://www.docker.com/products/docker-desktop)
2. Install the `.dmg` file
3. Launch Docker Desktop
4. Verify installation:

```bash
docker --version
# Output: Docker version 24.0.x

docker run hello-world
```

#### Method 2: Homebrew

```bash
# Install Docker
brew install --cask docker

# Start Docker Desktop
open -a Docker
```

### Linux Installation (Ubuntu/Debian)

```bash
# Update package index
sudo apt-get update

# Install prerequisites
sudo apt-get install \
    ca-certificates \
    curl \
    gnupg \
    lsb-release

# Add Docker's official GPG key
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# Set up repository
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install Docker Engine
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-compose-plugin

# Verify installation
sudo docker run hello-world

# Add your user to docker group (to run without sudo)
sudo usermod -aG docker $USER
newgrp docker
```

### Windows Installation

1. Install WSL 2 (Windows Subsystem for Linux)
2. Download Docker Desktop for Windows
3. Install and enable WSL 2 integration
4. Verify:

```powershell
docker --version
docker run hello-world
```

### Verify Installation

Run these commands to confirm everything works: You should be able to run these commands on your terminal or command prompt.

```bash
# Check Docker version
docker --version

# Check Docker Compose version
docker compose version

# View Docker info
docker info

# Run test container
docker run hello-world

# Check running containers
docker ps

# Check all containers (including stopped)
docker ps -a

# Check downloaded images
docker images
```

**Expected output for `docker run hello-world`:**

```bash
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
2db29710123e: Pull complete 
Digest: sha256:...
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.
```

---

## DOCKER COMMANDS

Docker commands follow a simple pattern: `docker <command> <options>`

### Essential Commands Overview

```bash
# Container Lifecycle
docker run      # Create and start container
docker start    # Start stopped container
docker stop     # Stop running container
docker restart  # Restart container
docker rm       # Remove container

# Image Management
docker pull     # Download image
docker build    # Build image from Dockerfile
docker push     # Upload image to registry
docker images   # List images
docker rmi      # Remove image

# Container Inspection
docker ps       # List running containers
docker logs     # View container logs
docker exec     # Execute command in container
docker inspect  # Detailed container info
docker stats    # Container resource usage
```

### 1. Container Commands

#### `docker run` - Create and Start Container

The most important command! Creates and starts a container from an image.

**Basic syntax:**

```bash
docker run [OPTIONS] IMAGE [COMMAND]
```

**Simple example:**

```bash
# Run nginx web server
docker run nginx
```

**Common options:**

```bash
# Run in detached mode (background)
docker run -d nginx

# Name your container
docker run --name my-nginx nginx

# Map ports (host:container)
docker run -p 8080:80 nginx

# Set environment variables
docker run -e MY_VAR=value nginx

# Mount a volume
docker run -v /host/path:/container/path nginx

# Remove container after it stops
docker run --rm nginx

# Interactive mode with terminal
docker run -it ubuntu bash

# Combine options
docker run -d -p 8080:80 --name web nginx
```

**Real-world examples:**

```bash
# Run MySQL database
docker run -d \
  --name mysql-db \
  -e MYSQL_ROOT_PASSWORD=secret \
  -e MYSQL_DATABASE=myapp \
  -p 3306:3306 \
  -v mysql-data:/var/lib/mysql \
  mysql:8.0

# Run Python application
docker run -d \
  --name python-app \
  -p 5000:5000 \
  -v $(pwd):/app \
  -w /app \
  python:3.11 \
  python app.py

# Run Redis cache
docker run -d \
  --name redis \
  -p 6379:6379 \
  redis:alpine
```

#### `docker ps` - List Containers

```bash
# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Show only container IDs
docker ps -q

# Show last created container
docker ps -l

# Custom format
docker ps --format "table {{.ID}}\t{{.Names}}\t{{.Status}}"
```

**Example output:**

```bash
CONTAINER ID   IMAGE     COMMAND                  CREATED        STATUS        PORTS                  NAMES
abc123def456   nginx     "/docker-entrypoint.…"   2 hours ago    Up 2 hours    0.0.0.0:8080->80/tcp   web
789ghi012jkl   mysql     "docker-entrypoint.s…"   3 hours ago    Up 3 hours    3306/tcp, 33060/tcp    mysql-db
```

#### `docker start/stop/restart`

```bash
# Start stopped container
docker start container_name

# Stop running container
docker stop container_name

# Restart container
docker restart container_name

# Stop all running containers
docker stop $(docker ps -q)

# Start multiple containers
docker start web db redis
```

#### `docker rm` - Remove Containers

```bash
# Remove stopped container
docker rm container_name

# Force remove running container
docker rm -f container_name

# Remove all stopped containers
docker container prune

# Remove container after it stops (use with run)
docker run --rm nginx

# Remove multiple containers
docker rm container1 container2 container3
```

#### `docker logs` - View Container Logs

```bash
# View logs
docker logs container_name

# Follow logs in real-time
docker logs -f container_name

# Show last 100 lines
docker logs --tail 100 container_name

# Show logs with timestamps
docker logs -t container_name

# Combine options
docker logs -f --tail 50 container_name
```

#### `docker exec` - Execute Commands in Running Container

```bash
# Execute command
docker exec container_name ls -la

# Interactive shell
docker exec -it container_name bash

# Run as specific user
docker exec -u root container_name whoami

# Set environment variables
docker exec -e VAR=value container_name env
```

**Practical examples:**

```bash
# Access MySQL CLI
docker exec -it mysql-db mysql -uroot -p

# Check Python version in container
docker exec python-app python --version

# View nginx config
docker exec web cat /etc/nginx/nginx.conf

# Install package in running container (temporary!)
docker exec -it container_name apt-get update && apt-get install -y vim
```

#### `docker inspect` - Detailed Information

```bash
# Get all info (JSON format)
docker inspect container_name

# Get specific field
docker inspect -f '{{.NetworkSettings.IPAddress}}' container_name

# Get multiple fields
docker inspect -f '{{.Name}} - {{.State.Status}}' container_name

# Inspect multiple containers
docker inspect container1 container2
```

#### `docker stats` - Resource Usage

```bash
# Show resource usage for all running containers
docker stats

# Show specific containers
docker stats container1 container2

# Show once (no streaming)
docker stats --no-stream

# Custom format
docker stats --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}"
```

**Example output:**

```bash
CONTAINER ID   NAME      CPU %     MEM USAGE / LIMIT     MEM %     NET I/O           BLOCK I/O
abc123def456   web       0.01%     5.5MiB / 7.775GiB     0.07%     1.2kB / 0B        0B / 0B
789ghi012jkl   mysql-db  0.15%     380MiB / 7.775GiB     4.77%     648B / 0B         0B / 4.1kB
```

### 2. Image Commands

#### `docker images` - List Images

```bash
# List all images
docker images

# List images with digests
docker images --digests

# Show all images (including intermediate)
docker images -a

# Filter images
docker images "python*"

# Custom format
docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
```

#### `docker pull` - Download Image

```bash
# Pull latest version
docker pull nginx

# Pull specific version
docker pull nginx:1.25

# Pull from specific registry
docker pull myregistry.com/myapp:v1.0

# Pull all tags of an image
docker pull -a nginx
```

#### `docker build` - Build Image

```bash
# Build from Dockerfile in current directory
docker build .

# Build and tag image
docker build -t myapp:v1.0 .

# Build with custom Dockerfile name
docker build -f Dockerfile.prod -t myapp:prod .

# Build with build arguments
docker build --build-arg VERSION=1.0 -t myapp .

# Build without cache
docker build --no-cache -t myapp .

# Build with target stage (multi-stage builds)
docker build --target production -t myapp:prod .
```

#### `docker rmi` - Remove Images

```bash
# Remove image
docker rmi image_name

# Remove multiple images
docker rmi image1 image2 image3

# Remove by ID
docker rmi abc123

# Force remove
docker rmi -f image_name

# Remove all unused images
docker image prune

# Remove all images
docker rmi $(docker images -q)
```

#### `docker tag` - Tag Image

```bash
# Tag image
docker tag source_image:tag new_image:tag

# Example: prepare for pushing to Docker Hub
docker tag myapp:latest username/myapp:v1.0
docker tag myapp:latest username/myapp:latest
```

#### `docker push` - Upload Image

```bash
# Login to Docker Hub
docker login

# Push image
docker push username/myapp:v1.0

# Push all tags
docker push username/myapp --all-tags
```

### 3. System Commands

```bash
# Show Docker disk usage
docker system df

# Clean up everything unused
docker system prune

# Clean up everything including volumes
docker system prune -a --volumes

# Show Docker version and info
docker version
docker info
```

### 4. Volume Commands

```bash
# Create volume
docker volume create my-volume

# List volumes
docker volume ls

# Inspect volume
docker volume inspect my-volume

# Remove volume
docker volume rm my-volume

# Remove all unused volumes
docker volume prune
```

### 5. Network Commands

```bash
# Create network
docker network create my-network

# List networks
docker network ls

# Inspect network
docker network inspect my-network

# Connect container to network
docker network connect my-network container_name

# Disconnect container from network
docker network disconnect my-network container_name

# Remove network
docker network rm my-network
```

### Quick Reference Cheat Sheet

```bash
# Lifecycle
docker run -d --name web nginx          # Create and start
docker start web                         # Start
docker stop web                          # Stop
docker restart web                       # Restart
docker rm web                            # Remove

# Info
docker ps                                # List running
docker ps -a                             # List all
docker logs -f web                       # View logs
docker inspect web                       # Detailed info
docker stats                             # Resource usage

# Execute
docker exec -it web bash                 # Interactive shell
docker exec web ls -la                   # Run command

# Images
docker images                            # List images
docker pull nginx                        # Download image
docker build -t myapp .                  # Build image
docker rmi nginx                         # Remove image

# Cleanup
docker system prune                      # Clean unused data
docker rm $(docker ps -aq)              # Remove all containers
docker rmi $(docker images -q)          # Remove all images
```

---

## DOCKERFILE

A **Dockerfile** is a text file containing instructions to build a Docker image. Think of it as a recipe that tells Docker how to create your application's environment.

### Basic Structure

```string
┌─────────────────────────────┐
│       Dockerfile            │
│                             │
│  FROM ubuntu:22.04          │  ← Base image
│  RUN apt-get update         │  ← Execute commands
│  COPY app.py /app/          │  ← Copy files
│  WORKDIR /app               │  ← Set directory
│  CMD ["python", "app.py"]   │  ← Default command
└─────────────────────────────┘
              │
              │ docker build
              ▼
┌─────────────────────────────┐
│      Docker Image           │
└─────────────────────────────┘
```

### Dockerfile Instructions

#### 1. `FROM` - Base Image

Every Dockerfile must start with `FROM`. It specifies the base image to build upon.

```dockerfile
# Use official Python image
FROM python:3.11

# Use specific version
FROM node:18-alpine

# Use Ubuntu
FROM ubuntu:22.04

# Use multi-stage build (later stage)
FROM nginx:alpine AS production
```

#### 2. `WORKDIR` - Set Working Directory

Sets the working directory for subsequent instructions.

```dockerfile
FROM python:3.11

# Set working directory
WORKDIR /app

# All commands now execute in /app
COPY . .
RUN pip install -r requirements.txt
```

Without `WORKDIR`, you'd have to specify paths everywhere:

```dockerfile
# Without WORKDIR (verbose)
COPY . /app
RUN cd /app && pip install -r requirements.txt

# With WORKDIR (clean)
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
```

#### 3. `COPY` - Copy Files

Copies files from host to container.

```dockerfile
# Copy single file
COPY app.py /app/

# Copy directory
COPY ./src /app/src

# Copy multiple files
COPY app.py config.json /app/

# Copy everything
COPY . /app/

# Copy with wildcards
COPY *.py /app/
```

#### 4. `ADD` - Copy Files (with extras)

Similar to `COPY` but with additional features:

- Can extract tar files
- Can download from URLs

```dockerfile
# Copy file (same as COPY)
ADD app.py /app/

# Extract tar archive automatically
ADD archive.tar.gz /app/

# Download from URL (not recommended)
ADD https://example.com/file.txt /app/
```

**Best Practice:** Use `COPY` unless you need `ADD`'s special features.

#### 5. `RUN` - Execute Commands

Executes commands during image build.

```dockerfile
# Shell form (uses /bin/sh -c)
RUN apt-get update
RUN apt-get install -y python3

# Exec form (preferred)
RUN ["apt-get", "update"]

# Multiple commands in one RUN (reduces layers)
RUN apt-get update && \
    apt-get install -y \
    python3 \
    python3-pip \
    curl && \
    rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip install flask redis celery
```

**Why combine commands?**

```dockerfile
# Bad: Creates 3 layers, larger image
RUN apt-get update
RUN apt-get install -y python3
RUN rm -rf /var/lib/apt/lists/*

# Good: Creates 1 layer, smaller image
RUN apt-get update && \
    apt-get install -y python3 && \
    rm -rf /var/lib/apt/lists/*
```

#### 6. `CMD` - Default Command

Specifies the default command to run when container starts. **Only one CMD** per Dockerfile.

```dockerfile
# Exec form (preferred) - doesn't start a shell
CMD ["python", "app.py"]

# Shell form - runs in /bin/sh -c
CMD python app.py

# With arguments
CMD ["node", "server.js", "--port", "3000"]
```

**Can be overridden:**

```bash
# Uses CMD from Dockerfile
docker run myapp

# Overrides CMD
docker run myapp python debug.py
```

#### 7. `ENTRYPOINT` - Container Executable

Similar to `CMD` but harder to override. Defines the container as an executable.

```dockerfile
# Exec form
ENTRYPOINT ["python", "app.py"]

# Shell form
ENTRYPOINT python app.py
```

**Difference between CMD and ENTRYPOINT:**

```dockerfile
# CMD only
CMD ["python", "app.py"]
# docker run myapp            → python app.py
# docker run myapp python b.py → python b.py (replaced)

# ENTRYPOINT only
ENTRYPOINT ["python"]
# docker run myapp app.py     → python app.py
# docker run myapp test.py    → python test.py

# Both together
ENTRYPOINT ["python"]
CMD ["app.py"]
# docker run myapp            → python app.py
# docker run myapp test.py    → python test.py
```

#### 8. `ENV` - Environment Variables

Sets environment variables available during build and runtime.

```dockerfile
# Single variable
ENV NODE_ENV=production

# Multiple variables
ENV APP_PORT=8080 \
    APP_HOST=0.0.0.0 \
    DEBUG=false

# Using variables
ENV APP_HOME=/app
WORKDIR $APP_HOME
COPY . $APP_HOME
```

#### 9. `ARG` - Build Arguments

Variables only available during build time (not at runtime).

```dockerfile
# Define argument
ARG VERSION=1.0
ARG BUILD_DATE

# Use in Dockerfile
FROM python:3.11
LABEL version=$VERSION
RUN echo "Building version $VERSION on $BUILD_DATE"

# Build with arguments
# docker build --build-arg VERSION=2.0 --build-arg BUILD_DATE=2024-01-27 .
```

**ARG vs ENV:**

```dockerfile
ARG BUILD_TIME_VAR=hello      # Only during build
ENV RUNTIME_VAR=world         # During build AND runtime

# ARG is not available in running container
# ENV is available in running container
```

#### 10. `EXPOSE` - Document Ports

Informs Docker that the container listens on specific ports (documentation only).

```dockerfile
# Single port
EXPOSE 8080

# Multiple ports
EXPOSE 8080 8443

# With protocol
EXPOSE 8080/tcp
EXPOSE 53/udp
```

**Note:** `EXPOSE` doesn't actually publish the port. You still need `-p`:

```bash
docker run -p 8080:8080 myapp
```

#### 11. `VOLUME` - Define Mount Points

Creates a mount point for persistent data.

```dockerfile
# Single volume
VOLUME /data

# Multiple volumes
VOLUME ["/data", "/logs"]
```

#### 12. `USER` - Set User

Sets the user for subsequent instructions and runtime.

```dockerfile
# Create and switch to non-root user (security best practice)
RUN adduser --disabled-password --gecos '' appuser
USER appuser

# Back to root if needed
USER root
```

#### 13. `LABEL` - Add Metadata

Adds metadata to image.

```dockerfile
LABEL maintainer="you@example.com"
LABEL version="1.0"
LABEL description="My awesome application"

# Multiple labels
LABEL maintainer="you@example.com" \
      version="1.0" \
      description="My app"
```

### Complete Examples

#### Example 1: Python Flask Application

```dockerfile
# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first (better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser && \
    chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 5000

# Set environment variables
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# Run application
CMD ["flask", "run", "--host=0.0.0.0"]
```

**Build and run:**

```bash
docker build -t flask-app .
docker run -d -p 5000:5000 flask-app
```

#### Example 2: Node.js Application

```dockerfile
# Use Node.js Alpine (smaller image)
FROM node:18-alpine

# Create app directory
WORKDIR /usr/src/app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy app source
COPY . .

# Create non-root user
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nodejs -u 1001
USER nodejs

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD node healthcheck.js || exit 1

# Start application
CMD ["node", "server.js"]
```

#### Example 3: Multi-Stage Build (Go Application)

Multi-stage builds create smaller production images.

```dockerfile
# Stage 1: Build
FROM golang:1.21 AS builder

WORKDIR /app

# Copy go mod files
COPY go.mod go.sum ./
RUN go mod download

# Copy source code
COPY . .

# Build binary
RUN CGO_ENABLED=0 GOOS=linux go build -o main .

# Stage 2: Production
FROM alpine:latest

# Install ca-certificates for HTTPS
RUN apk --no-cache add ca-certificates

WORKDIR /root/

# Copy binary from builder
COPY --from=builder /app/main .

# Expose port
EXPOSE 8080

# Run
CMD ["./main"]
```

**Result:**

```string
Builder stage: ~800 MB (not in final image)
Final image: ~15 MB (tiny!)
```

#### Example 4: Static Website (Nginx)

```dockerfile
# Build stage
FROM node:18-alpine AS build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

# Production stage
FROM nginx:alpine

# Copy built files to nginx
COPY --from=build /app/dist /usr/share/nginx/html

# Copy custom nginx config
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

### Layer Caching and Optimization

Docker caches each layer. If nothing changes, it reuses the cached layer.

```dockerfile
# Bad order - cache busts on any code change
FROM python:3.11
COPY . .                          # Everything copied first
RUN pip install -r requirements.txt  # Reinstalls every time code changes

# Good order - cache friendly
FROM python:3.11
COPY requirements.txt .           # Copy dependencies first
RUN pip install -r requirements.txt  # Cached unless requirements change
COPY . .                          # Copy code last
```

**Build process:**

```string
Step 1: FROM python:3.11          [CACHED]
Step 2: COPY requirements.txt     [CACHED] (file unchanged)
Step 3: RUN pip install          [CACHED] (previous step cached)
Step 4: COPY . .                  [NEW] (code changed, only this rebuilds)
```

### .dockerignore File

Like `.gitignore`, but for Docker builds.

```bash
# .dockerignore
node_modules
npm-debug.log
.git
.gitignore
README.md
.env
*.md
.DS_Store
dist
build
.vscode
__pycache__
*.pyc
.pytest_cache
```

Benefits:

- Faster builds (less to copy)
- Smaller context
- More secure (excludes sensitive files)

### Building Images

```bash
# Basic build
docker build -t myapp:v1.0 .

# Build with different Dockerfile
docker build -f Dockerfile.prod -t myapp:prod .

# Build with arguments
docker build --build-arg ENV=production -t myapp .

# No cache (fresh build)
docker build --no-cache -t myapp .

# Build specific stage
docker build --target builder -t myapp-builder .

# See build process
docker build --progress=plain -t myapp .
```

---

## DOCKER IMAGES

Docker images are **read-only templates** used to create containers. They contain everything needed to run an application: code, runtime, libraries, and dependencies.

### Understanding Image Layers

Images are built from **layers**, stacked on top of each other:

```string
┌─────────────────────────────┐
│  Your Application Code      │  ← Layer 4 (added by you)
├─────────────────────────────┤
│  Python Packages            │  ← Layer 3 (pip install)
├─────────────────────────────┤
│  pip, setuptools            │  ← Layer 2 (Python tools)
├─────────────────────────────┤
│  Ubuntu Base System         │  ← Layer 1 (FROM ubuntu)
└─────────────────────────────┘
```

**Key benefits:**

- **Reusability**: Layers are shared between images
- **Efficiency**: Only changed layers need downloading
- **Speed**: Cached layers speed up builds

### Image Naming Convention

```string
[registry/][username/]repository[:tag]

Examples:
nginx                           → nginx:latest from Docker Hub
nginx:1.25                      → nginx version 1.25
python:3.11-slim               → slim variant of Python 3.11
myusername/myapp:v1.0          → my image on Docker Hub
registry.company.com/app:prod  → private registry image
```

### Viewing Image Details

```bash
# List all images
docker images

# Output:
# REPOSITORY    TAG       IMAGE ID       CREATED        SIZE
# nginx         latest    abc123def456   2 weeks ago    142MB
# python        3.11      789ghi012jkl   3 weeks ago    920MB

# Show image history (layers)
docker history nginx

# Output:
# IMAGE          CREATED        CREATED BY                                      SIZE
# abc123def456   2 weeks ago    CMD ["nginx" "-g" "daemon off;"]               0B
# <missing>      2 weeks ago    EXPOSE 80                                       0B
# <missing>      2 weeks ago    COPY nginx.conf /etc/nginx/                    1.23kB

# Detailed JSON information
docker inspect nginx

# Get specific info
docker inspect -f '{{.Architecture}}' nginx
docker inspect -f '{{.Config.Env}}' nginx
```

### Image Layers in Action

```dockerfile
FROM ubuntu:22.04                # Layer 1: ~77MB
RUN apt-get update               # Layer 2: ~25MB
RUN apt-get install -y python3   # Layer 3: ~50MB
COPY app.py /app/                # Layer 4: ~1KB
CMD ["python3", "/app/app.py"]   # Layer 5: 0B (metadata only)
```

**Build output shows layers:**

```string
Step 1/5 : FROM ubuntu:22.04
 ---> e4c58958181a
Step 2/5 : RUN apt-get update
 ---> Using cache
 ---> f8d42c6f4f5e
Step 3/5 : RUN apt-get install -y python3
 ---> Running in a1b2c3d4e5f6
 ---> g7h8i9j0k1l2
```

### Layer Caching Example

```bash
# First build
docker build -t myapp:v1 .
# Takes 2 minutes

# Change only app.py and rebuild
docker build -t myapp:v2 .
# Takes 5 seconds! (reuses layers 1-3)
```

### Image Size Optimization

#### 1. Use Slim/Alpine Variants

```dockerfile
# Full image (920MB)
FROM python:3.11

# Slim image (170MB) - Debian-based, smaller
FROM python:3.11-slim

# Alpine image (50MB) - Smallest, uses musl instead of glibc
FROM python:3.11-alpine
```

#### 2. Combine RUN Commands

```dockerfile
# Bad: Creates multiple layers
FROM ubuntu
RUN apt-get update              # Layer 1
RUN apt-get install -y python3  # Layer 2
RUN apt-get install -y curl     # Layer 3
RUN rm -rf /var/lib/apt/lists/* # Layer 4

# Good: Single layer
FROM ubuntu
RUN apt-get update && \
    apt-get install -y python3 curl && \
    rm -rf /var/lib/apt/lists/*  # Cleans up in same layer
```

#### 3. Multi-Stage Builds

```dockerfile
# Build stage (large)
FROM golang:1.21 AS builder
WORKDIR /app
COPY . .
RUN go build -o main .

# Production stage (tiny)
FROM alpine:latest
COPY --from=builder /app/main /main
CMD ["/main"]

# Final image is ~15MB instead of ~800MB!
```

#### 4. Use .dockerignore

```files
node_modules/
.git/
*.md
.env
tests/
```

### Image Commands Deep Dive

#### Pulling Images

```bash
# Pull latest
docker pull nginx

# Pull specific version
docker pull nginx:1.25.3

# Pull from private registry
docker login registry.company.com
docker pull registry.company.com/myapp:latest

# Pull all tags
docker pull --all-tags nginx
```

#### Building Images In Detail

```bash
# Build from Dockerfile
docker build -t myapp:v1.0 .

# Build with build args
docker build --build-arg VERSION=1.0 -t myapp .

# Build without cache
docker build --no-cache -t myapp .

# Build and show all output
docker build --progress=plain -t myapp .

# Build with custom Dockerfile
docker build -f Dockerfile.prod -t myapp:prod .

# Build multi-platform images
docker buildx build --platform linux/amd64,linux/arm64 -t myapp .
```

#### Tagging Images

```bash
# Tag image
docker tag myapp:v1.0 myapp:latest

# Tag for Docker Hub
docker tag myapp:v1.0 username/myapp:v1.0
docker tag myapp:v1.0 username/myapp:latest

# Tag for private registry
docker tag myapp:v1.0 registry.company.com/myapp:v1.0
```

#### Pushing Images

```bash
# Login to Docker Hub
docker login

# Push to Docker Hub
docker push username/myapp:v1.0
docker push username/myapp:latest

# Login to private registry
docker login registry.company.com

# Push to private registry
docker push registry.company.com/myapp:v1.0
```

#### Saving and Loading Images

```bash
# Save image to tar file
docker save myapp:v1.0 > myapp.tar
docker save -o myapp.tar myapp:v1.0

# Save multiple images
docker save -o images.tar myapp:v1.0 nginx:latest

# Load image from tar
docker load < myapp.tar
docker load -i myapp.tar

# Export container filesystem (loses history)
docker export container_name > container.tar

# Import as image
docker import container.tar myapp:imported
```

#### Removing Images

```bash
# Remove by name
docker rmi nginx

# Remove by ID
docker rmi abc123

# Force remove (even if containers exist)
docker rmi -f nginx

# Remove unused images
docker image prune

# Remove all unused images (including tagged)
docker image prune -a

# Remove multiple images
docker rmi $(docker images -q 'myapp:*')
```

### Image Inspection

```bash
# See image layers and commands
docker history nginx

# Detailed information
docker inspect nginx

# Get specific fields
docker inspect -f '{{.Architecture}}' nginx
docker inspect -f '{{.Os}}' nginx
docker inspect -f '{{.Config.Env}}' nginx
docker inspect -f '{{.Size}}' nginx

# Show image digest
docker images --digests nginx
```

### Practical Examples

#### Example 1: Creating Custom Python Image

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run
CMD ["python", "app.py"]
```

```bash
# Build
docker build -t mypythonapp:1.0 .

# Run
docker run -d -p 5000:5000 mypythonapp:1.0

# Push to Docker Hub
docker tag mypythonapp:1.0 username/mypythonapp:1.0
docker push username/mypythonapp:1.0
```

#### Example 2: Optimized Node.js Image

```dockerfile
FROM node:18-alpine AS build

WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:18-alpine AS production

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY --from=build /app/dist ./dist

USER node
CMD ["node", "dist/server.js"]
```

---

## DOCKER CONTAINERS

Containers are **running instances** of images. They are isolated, lightweight, and portable.

### Container Lifecycle

```string
     docker run
        │
        ▼
   ┌────────────┐
   │  CREATED   │
   └─────┬──────┘
         │ docker start
         ▼
   ┌────────────┐
   │  RUNNING   │ ◄──── docker restart
   └─────┬──────┘
         │ docker stop
         ▼
   ┌────────────┐
   │  STOPPED   │
   └─────┬──────┘
         │ docker rm
         ▼
   ┌────────────┐
   │  REMOVED   │
   └────────────┘
```

### Container vs Image

```string
┌──────────────────────┐
│   Docker Image       │  ← Read-only template
│   (Class/Blueprint)  │     Immutable
└──────────┬───────────┘     Shared across containers
           │
           │ docker run (creates instances)
           │
    ┌──────┴──────┬──────────┬──────────┐
    │             │          │          │
    ▼             ▼          ▼          ▼
┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐
│Container│  │Container│  │Container│  │Container│
│   #1   │  │   #2   │  │   #3   │  │   #4   │
└────────┘  └────────┘  └────────┘  └────────┘
  (Object)    (Object)    (Object)    (Object)
  Mutable     Mutable     Mutable     Mutable
```

### Running Containers

#### Basic Run

```bash
# Simple run (foreground)
docker run nginx

# Detached mode (background)
docker run -d nginx

# With name
docker run -d --name web nginx

# Interactive with terminal
docker run -it ubuntu bash

# Remove after exit
docker run --rm ubuntu echo "hello"
```

#### Port Mapping

```bash
# Map host port 8080 to container port 80
docker run -d -p 8080:80 nginx

# Map to random host port
docker run -d -p 80 nginx

# Map multiple ports
docker run -d -p 8080:80 -p 8443:443 nginx

# Map all exposed ports to random ports
docker run -d -P nginx

# Bind to specific interface
docker run -d -p 127.0.0.1:8080:80 nginx
```

**Port mapping diagram:**

```string
┌──────────────────┐
│   Host Machine   │
│                  │
│   Port 8080      │  ← External access
└────────┬─────────┘
         │ Port mapping (-p 8080:80)
         ▼
┌──────────────────┐
│   Container      │
│                  │
│   Port 80        │  ← nginx listens here
└──────────────────┘
```

#### Environment Variables

```bash
# Single variable
docker run -e ENV=production nginx

# Multiple variables
docker run \
  -e DB_HOST=localhost \
  -e DB_PORT=5432 \
  -e DB_NAME=myapp \
  nginx

# From file
docker run --env-file .env nginx

# .env file content:
# DB_HOST=localhost
# DB_PORT=5432
# DB_NAME=myapp
```

#### Volume Mounts

```bash
# Named volume
docker run -d -v mydata:/app/data nginx

# Bind mount (host path)
docker run -d -v /host/path:/container/path nginx

# Current directory
docker run -d -v $(pwd):/app nginx

# Read-only mount
docker run -d -v mydata:/app/data:ro nginx

# Multiple volumes
docker run -d \
  -v config:/etc/config \
  -v data:/var/data \
  nginx
```

### Managing Containers

#### Listing Containers

```bash
# Running containers
docker ps

# All containers
docker ps -a

# Latest container
docker ps -l

# Only IDs
docker ps -q

# Custom format
docker ps --format "table {{.ID}}\t{{.Names}}\t{{.Status}}\t{{.Ports}}"

# Filter by name
docker ps --filter "name=web"

# Filter by status
docker ps --filter "status=running"
```

#### Starting/Stopping

```bash
# Stop container (graceful, sends SIGTERM)
docker stop web

# Stop with timeout
docker stop -t 30 web

# Stop all running
docker stop $(docker ps -q)

# Kill container (forceful, sends SIGKILL)
docker kill web

# Start stopped container
docker start web

# Restart container
docker restart web

# Pause container (freeze processes)
docker pause web

# Unpause container
docker unpause web
```

#### Removing Containers

```bash
# Remove stopped container
docker rm web

# Force remove running container
docker rm -f web

# Remove multiple
docker rm web db cache

# Remove all stopped containers
docker container prune

# Remove all containers (stopped and running)
docker rm -f $(docker ps -aq)
```

### Interacting with Containers

#### Executing Commands

```bash
# Run command
docker exec web ls -la

# Interactive shell
docker exec -it web bash

# Run as root
docker exec -u root -it web bash

# Run command as specific user
docker exec -u www-data web whoami

# Set working directory
docker exec -w /app web ls
```

#### Viewing Logs

```bash
# View logs
docker logs web

# Follow logs (real-time)
docker logs -f web

# Last 100 lines
docker logs --tail 100 web

# Logs since timestamp
docker logs --since 2024-01-27T10:00:00 web

# Logs with timestamps
docker logs -t web

# Logs for last 10 minutes
docker logs --since 10m web
```

#### Copying Files

```bash
# Copy from container to host
docker cp web:/app/file.txt ./file.txt

# Copy from host to container
docker cp ./file.txt web:/app/file.txt

# Copy directory
docker cp web:/app/logs ./logs

# Copy to STDOUT
docker cp web:/app/config.json - > config.json
```

#### Inspecting Containers

```bash
# Full details
docker inspect web

# Get IP address
docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web

# Get ports
docker inspect -f '{{.NetworkSettings.Ports}}' web

# Get environment variables
docker inspect -f '{{.Config.Env}}' web

# Get mounted volumes
docker inspect -f '{{.Mounts}}' web
```

#### Resource Monitoring

```bash
# Real-time stats
docker stats

# Stats for specific containers
docker stats web db cache

# Single snapshot
docker stats --no-stream

# Memory and CPU limits
docker run -d \
  --memory="512m" \
  --cpus="1.5" \
  --name web \
  nginx
```

### Container Networking

#### Container Communication

```bash
# Create network
docker network create mynetwork

# Run containers on same network
docker run -d --name db --network mynetwork postgres
docker run -d --name web --network mynetwork nginx

# Containers can reach each other by name:
# web can connect to db using hostname "db"
```

#### Network Modes

```bash
# Bridge (default) - isolated network
docker run -d --network bridge nginx

# Host - uses host's network stack
docker run -d --network host nginx

# None - no networking
docker run -d --network none nginx

# Container - shares another container's network
docker run -d --name web nginx
docker run -d --network container:web redis
```

### Health Checks

```dockerfile
# In Dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost/ || exit 1
```

```bash
# Run with health check
docker run -d \
  --name web \
  --health-cmd="curl -f http://localhost/ || exit 1" \
  --health-interval=30s \
  --health-timeout=3s \
  --health-retries=3 \
  nginx

# Check health status
docker ps  # Shows (healthy) or (unhealthy)
docker inspect -f '{{.State.Health.Status}}' web
```

### Container Resource Limits

```bash
# Memory limit
docker run -d --memory="512m" nginx

# CPU limit
docker run -d --cpus="1.5" nginx

# Combined
docker run -d \
  --memory="1g" \
  --memory-swap="2g" \
  --cpus="2" \
  --name web \
  nginx

# Check limits
docker stats web
```

### Practical Examples in Containers

#### Example 1: Development Environment

```bash
# Run PostgreSQL
docker run -d \
  --name postgres-dev \
  -e POSTGRES_PASSWORD=secret \
  -e POSTGRES_DB=myapp \
  -v pgdata:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:15

# Run Redis
docker run -d \
  --name redis-dev \
  -p 6379:6379 \
  redis:alpine

# Run your app
docker run -d \
  --name myapp-dev \
  -p 3000:3000 \
  -v $(pwd):/app \
  -e DB_HOST=host.docker.internal \
  -e DB_PORT=5432 \
  -e REDIS_HOST=host.docker.internal \
  myapp:dev
```

#### Example 2: Debugging Container

```bash
# Run with shell access
docker run -it --rm \
  -v $(pwd):/app \
  -w /app \
  python:3.11 \
  bash

# Inside container:
# $ pip install -r requirements.txt
# $ python app.py
```

---

## DOCKER VOLUMES

Volumes provide **persistent storage** for containers. Container file systems are temporary—when a container is removed, its data is lost. Volumes solve this problem.

### Why Volumes?

**Without volumes:**

```string
Container created → Data written → Container removed → Data LOST!
```

**With volumes:**

```string
Container created → Data written to volume → Container removed → Data PERSISTS!
```

### Types of Storage

```string
┌─────────────────────────────────────────────────────────────┐
│                    Docker Storage Types                      │
└─────────────────────────────────────────────────────────────┘

1. VOLUMES (Recommended)
┌──────────────┐
│ Docker Area  │ /var/lib/docker/volumes/myvolume/_data
└──────────────┘
  • Managed by Docker
  • Best for persistence
  • Works on all platforms

2. BIND MOUNTS
┌──────────────┐
│ Host Path    │ /home/user/data → /container/data
└──────────────┘
  • Direct host path mapping
  • Good for development
  • Platform-specific paths

3. TMPFS MOUNTS (Linux only)
┌──────────────┐
│ Host Memory  │ RAM → Container (temporary)
└──────────────┘
  • Stored in memory
  • Fast but temporary
  • Sensitive data
```

### Named Volumes

Docker manages these volumes completely.

#### Creating Volumes

```bash
# Create volume
docker volume create mydata

# Create with driver options
docker volume create --driver local \
  --opt type=none \
  --opt device=/path/on/host \
  --opt o=bind \
  mydata

# List volumes
docker volume ls

# Inspect volume
docker volume inspect mydata
```

#### Using Volumes

```bash
# Mount volume to container
docker run -d \
  -v mydata:/app/data \
  --name web \
  nginx

# Multiple volumes
docker run -d \
  -v config:/etc/config \
  -v data:/var/data \
  -v logs:/var/logs \
  nginx

# Read-only volume
docker run -d \
  -v mydata:/app/data:ro \
  nginx
```

#### Volume Details

```bash
# Where is the volume data?
docker volume inspect mydata
# "Mountpoint": "/var/lib/docker/volumes/mydata/_data"

# Access volume data on host (requires root)
sudo ls -la /var/lib/docker/volumes/mydata/_data
```

### Bind Mounts

Direct mapping from host to container.

```bash
# Mount current directory
docker run -d \
  -v $(pwd):/app \
  --name web \
  nginx

# Absolute path
docker run -d \
  -v /home/user/website:/usr/share/nginx/html \
  nginx

# Windows path
docker run -d \
  -v C:\Users\username\website:/usr/share/nginx/html \
  nginx

# macOS path
docker run -d \
  -v /Users/username/website:/usr/share/nginx/html \
  nginx

# Read-only bind mount
docker run -d \
  -v $(pwd):/app:ro \
  nginx
```

**Bind mount diagram:**

```string
Host Machine                Container
┌─────────────────┐        ┌─────────────────┐
│                 │        │                 │
│  /home/user/    │◄──────►│   /app/         │
│    myproject/   │  sync  │                 │
│                 │        │                 │
└─────────────────┘        └─────────────────┘

Changes in either location are reflected in both!
```

### tmpfs Mounts (Linux Only)

Stores data in host memory, not disk.

```bash
# Create tmpfs mount
docker run -d \
  --tmpfs /app/temp:rw,size=100m,mode=1777 \
  nginx

# Use for sensitive temporary data
docker run -d \
  --tmpfs /app/secrets \
  myapp
```

### Volume Commands

```bash
# Create
docker volume create myvolume

# List all volumes
docker volume ls

# Inspect volume
docker volume inspect myvolume

# Remove volume
docker volume rm myvolume

# Remove all unused volumes
docker volume prune

# Remove with force
docker volume rm -f myvolume
```

### Volumes vs Bind Mounts

| Feature | Volumes | Bind Mounts |
| --------- | --------- | ------------- |
| **Managed by** | Docker | You |
| **Location** | Docker area | Any host path |
| **Backup** | Easier | Manual |
| **Cross-platform** | Yes | Path differences |
| **Performance** | Better (Docker Desktop) | Direct access |
| **Use case** | Production data | Development |

### Practical Examples in Data Persistence

#### Example 1: Database with Persistent Data

```bash
# Create volume for PostgreSQL
docker volume create postgres-data

# Run PostgreSQL with volume
docker run -d \
  --name postgres \
  -e POSTGRES_PASSWORD=secret \
  -v postgres-data:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:15

# Data persists even if container is removed
docker rm -f postgres

# Start new container with same data
docker run -d \
  --name postgres-new \
  -e POSTGRES_PASSWORD=secret \
  -v postgres-data:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:15
```

#### Example 2: Development with Live Reload

```bash
# Development server with live code updates
docker run -d \
  --name dev-server \
  -p 3000:3000 \
  -v $(pwd):/app \
  -v /app/node_modules \
  node:18 \
  npm run dev

# Changes in host code immediately reflect in container
```

#### Example 3: Sharing Volumes Between Containers

```bash
# Create shared volume
docker volume create shared-data

# Container 1 writes data
docker run -d \
  --name writer \
  -v shared-data:/data \
  alpine \
  sh -c "while true; do date > /data/timestamp.txt; sleep 5; done"

# Container 2 reads data
docker run -it --rm \
  -v shared-data:/data \
  alpine \
  sh -c "while true; do cat /data/timestamp.txt; sleep 2; done"
```

#### Example 4: Backup and Restore

```bash
# Backup volume to tar file
docker run --rm \
  -v mydata:/data \
  -v $(pwd):/backup \
  alpine \
  tar czf /backup/mydata-backup.tar.gz -C /data .

# Restore volume from tar file
docker run --rm \
  -v mydata:/data \
  -v $(pwd):/backup \
  alpine \
  tar xzf /backup/mydata-backup.tar.gz -C /data
```

#### Example 5: Named Volume with Options

```bash
# Create volume with NFS driver
docker volume create \
  --driver local \
  --opt type=nfs \
  --opt o=addr=192.168.1.100,rw \
  --opt device=:/path/to/share \
  nfs-volume

# Use it
docker run -d -v nfs-volume:/data nginx
```

---

## DOCKER PORTS

Port mapping connects container ports to host ports, making services accessible from outside.

### Understanding Port Mapping

```string
Outside World
    │
    │ Access via localhost:8080
    ▼
┌────────────────────────────────┐
│       Host Machine             │
│                                │
│   Port 8080 ◄─────────┐       │
└────────────────────────┼───────┘
                         │
                         │ Port mapping
                         │ (-p 8080:80)
                         │
┌────────────────────────┼───────┐
│       Container        │       │
│                        │       │
│         Port 80 ◄──────┘       │
│         (nginx)                │
└────────────────────────────────┘
```

### Port Mapping Syntax

```bash
-p HOST_PORT:CONTAINER_PORT

Examples:
-p 8080:80                    # Host 8080 → Container 80
-p 127.0.0.1:8080:80         # Localhost only
-p 8080:80/tcp               # TCP (default)
-p 8080:80/udp               # UDP
-p 8080-8090:8080-8090       # Port range
```

### Basic Port Mapping

```bash
# Map host 8080 to container 80
docker run -d -p 8080:80 nginx

# Access: http://localhost:8080

# Map multiple ports
docker run -d \
  -p 8080:80 \
  -p 8443:443 \
  nginx

# Random host port
docker run -d -p 80 nginx
# Docker assigns random port (e.g., 32768)

# Find assigned port
docker ps
# or
docker port container_name

# Map all exposed ports to random ports
docker run -d -P nginx
```

### Specific Interface Binding

```bash
# Bind to localhost only (not accessible from network)
docker run -d -p 127.0.0.1:8080:80 nginx

# Bind to specific IP
docker run -d -p 192.168.1.100:8080:80 nginx

# Bind to all interfaces (default)
docker run -d -p 0.0.0.0:8080:80 nginx
# or simply
docker run -d -p 8080:80 nginx
```

### Protocol Specification

```bash
# TCP (default)
docker run -d -p 8080:80/tcp nginx

# UDP
docker run -d -p 53:53/udp dns-server

# Both TCP and UDP
docker run -d \
  -p 53:53/tcp \
  -p 53:53/udp \
  dns-server
```

### Port Commands

```bash
# Check mapped ports
docker ps

# Output shows: 0.0.0.0:8080->80/tcp

# Get port mapping for container
docker port container_name

# Get specific port mapping
docker port container_name 80
```

### EXPOSE in Dockerfile

`EXPOSE` documents which ports the container listens on but doesn't publish them.

```dockerfile
# Dockerfile
FROM nginx
EXPOSE 80 443

# Still need -p to access from host
# docker run -d -p 8080:80 myapp
```

### Practical Examples in Port Mapping

#### Example 1: Web Server

```bash
# Run nginx on port 8080
docker run -d \
  --name web \
  -p 8080:80 \
  nginx

# Access at http://localhost:8080
```

#### Example 2: Multiple Web Servers

```bash
# Run multiple nginx instances
docker run -d --name web1 -p 8081:80 nginx
docker run -d --name web2 -p 8082:80 nginx
docker run -d --name web3 -p 8083:80 nginx

# Access at:
# http://localhost:8081
# http://localhost:8082
# http://localhost:8083
```

#### Example 3: Database

```bash
# PostgreSQL
docker run -d \
  --name postgres \
  -e POSTGRES_PASSWORD=secret \
  -p 5432:5432 \
  postgres:15

# Connect from host: psql -h localhost -p 5432 -U postgres

# MySQL
docker run -d \
  --name mysql \
  -e MYSQL_ROOT_PASSWORD=secret \
  -p 3306:3306 \
  mysql:8.0

# Connect from host: mysql -h localhost -P 3306 -u root -p
```

#### Example 4: Full Stack Application

```bash
# Backend API
docker run -d \
  --name api \
  -p 5000:5000 \
  myapp-backend

# Frontend
docker run -d \
  --name frontend \
  -p 3000:3000 \
  -e API_URL=http://localhost:5000 \
  myapp-frontend

# Database
docker run -d \
  --name db \
  -p 5432:5432 \
  -e POSTGRES_PASSWORD=secret \
  postgres:15
```

### Common Port Conflicts

```bash
# Error: port is already allocated
docker run -d -p 8080:80 nginx
# ERROR: Bind for 0.0.0.0:8080 failed: port is already allocated

# Solutions:
# 1. Use different port
docker run -d -p 8081:80 nginx

# 2. Stop container using that port
docker ps  # Find container
docker stop container_name

# 3. Check what's using the port
# macOS/Linux:
lsof -i :8080
# or
netstat -tulpn | grep 8080

# Windows:
netstat -ano | findstr :8080
```

### Port Security Considerations

```bash
# Bad: Exposed to entire network
docker run -d -p 0.0.0.0:5432:5432 postgres

# Better: Localhost only
docker run -d -p 127.0.0.1:5432:5432 postgres

# Best: Use networks, no port exposure
docker network create mynet
docker run -d --network mynet --name db postgres
docker run -d --network mynet --name web myapp
# web can connect to db:5432 internally
# no ports exposed to host
```

---

## DOCKER COMPOSE

Docker Compose is a tool for defining and running **multi-container** applications. Instead of running multiple `docker run` commands, you define everything in a single `docker-compose.yml` file.

### Why Docker Compose?

**Without Compose:**

```bash
# Create network
docker network create myapp-network

# Run database
docker run -d \
  --name db \
  --network myapp-network \
  -e POSTGRES_PASSWORD=secret \
  -v pgdata:/var/lib/postgresql/data \
  postgres:15

# Run Redis
docker run -d \
  --name redis \
  --network myapp-network \
  redis:alpine

# Run backend
docker run -d \
  --name backend \
  --network myapp-network \
  -e DB_HOST=db \
  -e REDIS_HOST=redis \
  -p 5000:5000 \
  myapp-backend

# Run frontend
docker run -d \
  --name frontend \
  -p 3000:3000 \
  -e API_URL=http://localhost:5000 \
  myapp-frontend
```

**With Compose:**

```bash
docker compose up
```

### Docker Compose File Structure

```yaml
version: '3.8'  # Compose file version

services:        # Define containers
  service1:
    ...
  service2:
    ...

networks:        # Define networks (optional)
  ...

volumes:         # Define volumes (optional)
  ...
```

### Basic Example

**docker-compose.yml:**

```yaml
version: '3.8'

services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html
```

**Commands:**

```bash
# Start services
docker compose up

# Start in detached mode
docker compose up -d

# Stop services
docker compose down

# View logs
docker compose logs

# View running services
docker compose ps
```

### Building Custom Images

```yaml
version: '3.8'

services:
  web:
    build: .                    # Build from Dockerfile in current directory
    ports:
      - "3000:3000"

  # OR with options
  api:
    build:
      context: ./api            # Directory with Dockerfile
      dockerfile: Dockerfile.prod
      args:
        VERSION: 1.0
    ports:
      - "5000:5000"
```

### Environment Variables Setting

```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
      POSTGRES_USER: admin
      POSTGRES_DB: myapp

  # OR from .env file
  web:
    image: myapp
    env_file:
      - .env
      - .env.local

  # OR both
  app:
    image: myapp
    environment:
      NODE_ENV: production
    env_file:
      - .env
```

**.env file:**

```env
DB_HOST=db
DB_PORT=5432
REDIS_HOST=redis
```

### Volumes in Compose

```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    volumes:
      # Named volume
      - pgdata:/var/lib/postgresql/data
      
      # Bind mount
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
      
      # Anonymous volume
      - /var/lib/postgresql/backup

# Declare named volumes
volumes:
  pgdata:
```

### Networks in Compose

```yaml
version: '3.8'

services:
  web:
    image: nginx
    networks:
      - frontend
      - backend

  api:
    image: myapp-api
    networks:
      - backend
      - database

  db:
    image: postgres
    networks:
      - database

# Define networks
networks:
  frontend:
  backend:
  database:
```

**Default behavior:**
Compose automatically creates a network for all services.

```yaml
# These can communicate without explicit network definition
services:
  web:
    image: nginx
  api:
    image: myapp
# web can reach api using hostname "api"
```

### Depends On

Control startup order:

```yaml
version: '3.8'

services:
  web:
    image: myapp
    depends_on:
      - db
      - redis

  db:
    image: postgres:15

  redis:
    image: redis:alpine

# Startup order: db → redis → web
```

**Note:** `depends_on` waits for container to start, not for service to be ready!

For proper health checks:

```yaml
services:
  web:
    image: myapp
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:15
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
```

### Complete Example: Full Stack App

**docker-compose.yml:**

```yaml
version: '3.8'

services:
  # Frontend
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://localhost:5000
    depends_on:
      - backend
    volumes:
      - ./frontend:/app
      - /app/node_modules
    networks:
      - frontend-network

  # Backend API
  backend:
    build: ./backend
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://postgres:secret@db:5432/myapp
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./backend:/app
    networks:
      - frontend-network
      - backend-network

  # Database
  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
      POSTGRES_USER: postgres
      POSTGRES_DB: myapp
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    networks:
      - backend-network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis Cache
  redis:
    image: redis:alpine
    networks:
      - backend-network
    volumes:
      - redis-data:/data

  # Nginx Reverse Proxy
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - frontend
      - backend
    networks:
      - frontend-network

volumes:
  postgres-data:
  redis-data:

networks:
  frontend-network:
  backend-network:
```

### Docker Compose Commands

```bash
# Start services
docker compose up

# Start in background
docker compose up -d

# Build images before starting
docker compose up --build

# Force recreate containers
docker compose up --force-recreate

# Scale services
docker compose up --scale web=3

# Stop services
docker compose stop

# Start stopped services
docker compose start

# Restart services
docker compose restart

# Pause services
docker compose pause

# Unpause services
docker compose unpause

# Stop and remove containers, networks
docker compose down

# Stop and remove containers, networks, volumes
docker compose down -v

# Stop and remove everything including images
docker compose down --rmi all

# View running services
docker compose ps

# View all services (including stopped)
docker compose ps -a

# View logs
docker compose logs

# Follow logs
docker compose logs -f

# Logs for specific service
docker compose logs frontend

# Execute command in service
docker compose exec web bash

# Run one-off command
docker compose run web python manage.py migrate

# View resource usage
docker compose top

# Validate compose file
docker compose config

# View images used
docker compose images

# Pull latest images
docker compose pull
```

### Override Files

Create different configurations for dev/prod:

**docker-compose.yml** (base):

```yaml
version: '3.8'
services:
  web:
    image: myapp
    ports:
      - "3000:3000"
```

**docker-compose.override.yml** (auto-loaded in dev):

```yaml
version: '3.8'
services:
  web:
    volumes:
      - ./src:/app/src
    environment:
      - DEBUG=true
```

**docker-compose.prod.yml** (production):

```yaml
version: '3.8'
services:
  web:
    environment:
      - DEBUG=false
    restart: always
```

**Usage:**

```bash
# Development (uses override automatically)
docker compose up

# Production
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Best Practices

1. **Use specific image versions**

```yaml
# Bad
image: nginx

# Good
image: nginx:1.25.3
```

1. **Use health checks**

```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost/health"]
  interval: 30s
  timeout: 3s
  retries: 3
```

1. **Use restart policies**

```yaml
restart: unless-stopped  # or always, on-failure, no
```

1. **Resource limits**

```yaml
deploy:
  resources:
    limits:
      cpus: '0.5'
      memory: 512M
```

---

## DOCKER NETWORKS

Docker networks allow containers to communicate with each other and the outside world. By default, containers are isolated but can be connected through networks.

### Network Types

Docker provides several network drivers:

```string
┌──────────────────────────────────────────────────────┐
│              Docker Network Drivers                   │
└──────────────────────────────────────────────────────┘

1. BRIDGE (Default)
   • Private internal network on host
   • Containers can communicate with each other
   • Need port mapping to access from host

2. HOST
   • Removes network isolation
   • Container uses host's network directly
   • No port mapping needed

3. NONE
   • Complete network isolation
   • No networking at all
   • Useful for security

4. OVERLAY
   • Spans multiple Docker hosts
   • Used in Docker Swarm
   • For distributed applications

5. MACVLAN
   • Assigns MAC address to container
   • Container appears as physical device
   • Direct access to physical network
```

### Default Bridge Network

Automatically created by Docker:

```bash
# List networks
docker network ls

# Output:
# NETWORK ID     NAME      DRIVER    SCOPE
# abc123         bridge    bridge    local
# def456         host      host      local
# ghi789         none      null      local

# Containers on default bridge
docker run -d --name web1 nginx
docker run -d --name web2 nginx

# They can communicate via IP but NOT container name
```

### Custom Bridge Networks

**Recommended for production** - allows name resolution:

```bash
# Create custom network
docker network create mynetwork

# Run containers on network
docker run -d --name db --network mynetwork postgres
docker run -d --name web --network mynetwork nginx

# web can reach db using hostname "db"
```

**Diagram:**

```string
┌─────────────────────────────────────────┐
│      Custom Bridge Network (mynetwork)  │
│                                         │
│  ┌──────────┐          ┌──────────┐   │
│  │    web   │          │    db    │   │
│  │          │◄────────►│          │   │
│  │hostname: │  Comm.   │hostname: │   │
│  │  "web"   │          │   "db"   │   │
│  └──────────┘          └──────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

### Network Commands

```bash
# Create network
docker network create mynetwork

# Create with options
docker network create \
  --driver bridge \
  --subnet 172.18.0.0/16 \
  --gateway 172.18.0.1 \
  mynetwork

# List networks
docker network ls

# Inspect network
docker network inspect mynetwork

# Connect container to network
docker network connect mynetwork container_name

# Disconnect container from network
docker network disconnect mynetwork container_name

# Remove network
docker network rm mynetwork

# Remove all unused networks
docker network prune
```

### Container Communication in Networks

#### Same Network

```bash
# Create network
docker network create app-network

# Run PostgreSQL
docker run -d \
  --name database \
  --network app-network \
  postgres:15

# Run application
docker run -d \
  --name backend \
  --network app-network \
  -e DB_HOST=database \
  -e DB_PORT=5432 \
  myapp

# backend connects to: postgresql://database:5432
```

#### Multiple Networks

Containers can belong to multiple networks:

```bash
# Create networks
docker network create frontend
docker network create backend

# Web server on both networks
docker run -d \
  --name web \
  --network frontend \
  nginx

docker network connect backend web

# API only on backend
docker run -d \
  --name api \
  --network backend \
  myapi

# Database only on backend
docker run -d \
  --name db \
  --network backend \
  postgres

# Result:
# web can talk to api (both on backend)
# api can talk to db (both on backend)
# web CANNOT directly talk to db (not on same network)
```

**Security diagram:**

```string
Frontend Network
┌─────────────────────────┐
│      ┌──────────┐       │
│      │   web    │       │
│      └─────┬────┘       │
│            │            │
└────────────┼────────────┘
             │
   ┌─────────┴─────────┐
   │                   │
Backend Network        │
┌──────────────────────┼─┐
│      ┌───────────────┘ │
│      │                 │
│  ┌───▼───┐  ┌───────┐ │
│  │  api  │  │  db   │ │
│  └───────┘  └───────┘ │
│                        │
└────────────────────────┘
```

### Host Network

Container uses host's network stack directly:

```bash
# Use host network
docker run -d --network host nginx

# No port mapping needed!
# Access directly at http://localhost
# (nginx listens on port 80)
```

**Limitations:**

- Only works on Linux
- Can't run multiple containers on same port
- Less isolation

### None Network

Complete network isolation:

```bash
# No networking
docker run -d --network none alpine

# Useful for:
# - Batch processing
# - High security requirements
# - Testing
```

### Network Aliases

Give containers multiple hostnames:

```bash
docker network create mynetwork

# Container with aliases
docker run -d \
  --name db \
  --network mynetwork \
  --network-alias database \
  --network-alias postgres \
  postgres:15

# Can be reached as:
# - db
# - database
# - postgres
```

### DNS Resolution

Docker provides automatic DNS:

```bash
# Create network
docker network create app-net

# Run containers
docker run -d --name web --network app-net nginx
docker run -d --name api --network app-net myapi

# From web container:
docker exec web ping api        # Works!
docker exec web ping api.app-net # Also works (FQDN)
```

### Network Inspection

```bash
# See network details
docker network inspect mynetwork

# Shows:
# - Connected containers
# - IP addresses
# - Subnet
# - Gateway

# Get container's IP
docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' container_name

# Get all IPs in network
docker network inspect -f '{{range .Containers}}{{.Name}}: {{.IPv4Address}}{{println}}{{end}}' mynetwork
```

### Practical Examples in Networking

#### Example 1: Three-Tier Application

```bash
# Create networks
docker network create frontend-net
docker network create backend-net

# Database (backend only)
docker run -d \
  --name postgres \
  --network backend-net \
  -e POSTGRES_PASSWORD=secret \
  postgres:15

# API (both networks)
docker run -d \
  --name api \
  --network backend-net \
  -e DATABASE_URL=postgresql://postgres:5432 \
  myapi

docker network connect frontend-net api

# Web (frontend only)
docker run -d \
  --name web \
  --network frontend-net \
  -p 80:80 \
  -e API_URL=http://api:5000 \
  myweb
```

#### Example 2: Microservices

```bash
# Create network
docker network create microservices

# Service discovery network
docker run -d \
  --name service-a \
  --network microservices \
  service-a:latest

docker run -d \
  --name service-b \
  --network microservices \
  service-b:latest

docker run -d \
  --name service-c \
  --network microservices \
  service-c:latest

# All services can find each other by name
```

#### Example 3: Docker Compose with Networks

```yaml
version: '3.8'

services:
  web:
    image: nginx
    networks:
      - frontend
    ports:
      - "80:80"

  api:
    image: myapi
    networks:
      - frontend
      - backend
    environment:
      - DB_HOST=db

  db:
    image: postgres:15
    networks:
      - backend
    environment:
      - POSTGRES_PASSWORD=secret
    volumes:
      - db-data:/var/lib/postgresql/data

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
    internal: true  # No external access

volumes:
  db-data:
```

---

## DOCKER REGISTRY

A Docker Registry is a storage and distribution system for Docker images. Docker Hub is the default public registry, but you can use private registries too.

### Docker Hub

The default public registry at hub.docker.com

```bash
# Login
docker login

# Login to specific registry
docker login registry.company.com

# Pull image (default: Docker Hub)
docker pull nginx
docker pull ubuntu:22.04
docker pull postgres:15-alpine

# Pull from user repository
docker pull username/myapp:v1.0

# Push image
docker tag myapp:latest username/myapp:v1.0
docker push username/myapp:v1.0

# Logout
docker logout
```

### Tagging for Registries

```bash
# Docker Hub
docker tag myapp:latest username/myapp:latest
docker tag myapp:latest username/myapp:v1.0

# Private registry
docker tag myapp:latest registry.company.com/myapp:latest

# AWS ECR
docker tag myapp:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/myapp:latest

# Google GCR
docker tag myapp:latest gcr.io/project-id/myapp:latest

# Azure ACR
docker tag myapp:latest myregistry.azurecr.io/myapp:latest
```

### Push to Docker Hub

Complete workflow:

```bash
# 1. Build image
docker build -t myapp:v1.0 .

# 2. Login to Docker Hub
docker login
# Enter username and password

# 3. Tag with username
docker tag myapp:v1.0 username/myapp:v1.0
docker tag myapp:v1.0 username/myapp:latest

# 4. Push
docker push username/myapp:v1.0
docker push username/myapp:latest

# 5. Now anyone can pull
docker pull username/myapp:latest
```

### Private Docker Registry

Run your own registry:

```bash
# Start registry
docker run -d \
  -p 5000:5000 \
  --name registry \
  -v registry-data:/var/lib/registry \
  registry:2

# Tag image for local registry
docker tag myapp:latest localhost:5000/myapp:latest

# Push to local registry
docker push localhost:5000/myapp:latest

# Pull from local registry
docker pull localhost:5000/myapp:latest

# List images in registry
curl http://localhost:5000/v2/_catalog
```

### Private Registry with Authentication

```bash
# Create password file
mkdir auth
docker run --rm \
  --entrypoint htpasswd \
  httpd:2 -Bbn admin password > auth/htpasswd

# Run registry with auth
docker run -d \
  -p 5000:5000 \
  --name registry \
  -v $(pwd)/auth:/auth \
  -e REGISTRY_AUTH=htpasswd \
  -e REGISTRY_AUTH_HTPASSWD_PATH=/auth/htpasswd \
  -e REGISTRY_AUTH_HTPASSWD_REALM="Registry Realm" \
  -v registry-data:/var/lib/registry \
  registry:2

# Login
docker login localhost:5000
# Username: admin
# Password: password
```

### Cloud Registries

#### AWS ECR (Elastic Container Registry)

```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  123456789.dkr.ecr.us-east-1.amazonaws.com

# Tag image
docker tag myapp:latest \
  123456789.dkr.ecr.us-east-1.amazonaws.com/myapp:latest

# Push
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/myapp:latest
```

#### Google GCR (Google Container Registry)

```bash
# Configure Docker to use gcloud
gcloud auth configure-docker

# Tag image
docker tag myapp:latest gcr.io/project-id/myapp:latest

# Push
docker push gcr.io/project-id/myapp:latest
```

#### Azure ACR (Azure Container Registry)

```bash
# Login
az acr login --name myregistry

# Tag image
docker tag myapp:latest myregistry.azurecr.io/myapp:latest

# Push
docker push myregistry.azurecr.io/myapp:latest
```

---

## BEST PRACTICES

### 1. Dockerfile Best Practices

#### Use Official Base Images

```dockerfile
# Good
FROM python:3.11-slim
FROM node:18-alpine
FROM nginx:alpine

# Avoid
FROM ubuntu  # Then manually installing everything
```

#### Use Specific Tags

```dockerfile
# Bad - unpredictable
FROM python:latest

# Good - reproducible
FROM python:3.11.5-slim
```

#### Minimize Layers

```dockerfile
# Bad - Multiple layers
RUN apt-get update
RUN apt-get install -y python3
RUN apt-get install -y curl
RUN apt-get install -y git

# Good - Single layer
RUN apt-get update && \
    apt-get install -y \
    python3 \
    curl \
    git && \
    rm -rf /var/lib/apt/lists/*
```

#### Order Instructions Properly

```dockerfile
# Bad - cache busts on any code change
COPY . /app
RUN pip install -r requirements.txt

# Good - cache friendly
COPY requirements.txt /app/
RUN pip install -r requirements.txt
COPY . /app
```

#### Use .dockerignore

```file
# .dockerignore
.git
.gitignore
node_modules
npm-debug.log
Dockerfile
.dockerignore
README.md
.env
.vscode
dist
build
*.log
```

#### Use Multi-Stage Builds

```dockerfile
# Build stage
FROM node:18 AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Production stage
FROM node:18-alpine
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY package*.json ./
RUN npm ci --only=production
CMD ["node", "dist/server.js"]
```

#### Run as Non-Root User

```dockerfile
# Create user
RUN adduser --disabled-password --gecos '' appuser

# Switch to user
USER appuser

# Set ownership
RUN chown -R appuser:appuser /app
```

#### Use COPY Instead of ADD

```dockerfile
# Preferred
COPY app.py /app/

# Only use ADD for tar extraction
ADD archive.tar.gz /app/
```

### 2. Security Best Practices

#### Scan Images for Vulnerabilities

```bash
# Using Docker Scout
docker scout cves myapp:latest

# Using Trivy
trivy image myapp:latest

# Using Snyk
snyk container test myapp:latest
```

#### Don't Store Secrets in Images

```dockerfile
# Bad
ENV API_KEY=secret123

# Good - use runtime secrets
# docker run -e API_KEY=$API_KEY myapp
```

#### Use Read-Only Filesystems

```bash
docker run --read-only -v /app/tmp:/tmp myapp
```

#### Limit Container Resources

```bash
docker run -d \
  --memory="512m" \
  --cpus="1.0" \
  --pids-limit=100 \
  myapp
```

#### Use Health Checks

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost/ || exit 1
```

### 3. Performance Best Practices

#### Use Alpine Images

```dockerfile
# Regular: 920MB
FROM python:3.11

# Slim: 170MB
FROM python:3.11-slim

# Alpine: 50MB
FROM python:3.11-alpine
```

#### Leverage Build Cache

```dockerfile
# Dependencies rarely change - cache them
COPY requirements.txt .
RUN pip install -r requirements.txt

# Code changes often - copy last
COPY . .
```

#### Use .dockerignore to Exclude Unnecessary Files

Reduces build context size and speeds up builds.

#### Clean Up in Same Layer

```dockerfile
RUN apt-get update && \
    apt-get install -y package && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*
```

### 4. Container Best Practices

#### One Process Per Container

```bash
# Bad - multiple processes
docker run app-with-nginx-and-app

# Good - separate containers
docker run nginx
docker run myapp
```

#### Use Volumes for Persistent Data

```bash
# Good
docker run -v pgdata:/var/lib/postgresql/data postgres

# Bad - data lost when container removed
docker run postgres
```

#### Always Use Restart Policies

```bash
# Development
docker run --restart=no myapp

# Production
docker run --restart=unless-stopped myapp
docker run --restart=always myapp
```

#### Name Your Containers

```bash
# Good
docker run --name web nginx

# Bad
docker run nginx  # Random name like "silly_tesla"
```

### 5. Docker Compose Best Practices

```yaml
version: '3.8'

services:
  web:
    # Use specific versions
    image: nginx:1.25.3
    
    # Always restart in production
    restart: unless-stopped
    
    # Health checks
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost"]
      interval: 30s
      timeout: 3s
      retries: 3
    
    # Resource limits
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M
    
    # Use environment files
    env_file:
      - .env
    
    # Named volumes
    volumes:
      - web-data:/usr/share/nginx/html
    
    # Explicit networks
    networks:
      - frontend

volumes:
  web-data:

networks:
  frontend:
```

### 6. Production Deployment

#### Use Docker Swarm or Kubernetes

```bash
# Docker Swarm
docker swarm init
docker stack deploy -c docker-compose.yml myapp

# Kubernetes
kubectl apply -f deployment.yaml
```

#### Implement Logging

```bash
# Use logging driver
docker run --log-driver=json-file \
  --log-opt max-size=10m \
  --log-opt max-file=3 \
  myapp
```

#### Monitor Resources

```bash
# Real-time monitoring
docker stats

# Third-party tools
# - Prometheus + Grafana
# - Datadog
# - New Relic
```

#### CI/CD Pipeline

```yaml
# Example GitHub Actions
name: Docker Build and Push

on:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build image
        run: docker build -t myapp:latest .
      
      - name: Run tests
        run: docker run --rm myapp:latest pytest
      
      - name: Push to registry
        run: |
          docker login -u ${{ secrets.DOCKER_USERNAME }} -p ${{ secrets.DOCKER_PASSWORD }}
          docker push myapp:latest
```

---

## ADVANCED TOPICS

### Docker Build Kit

Enhanced build system with better performance:

```bash
# Enable BuildKit
export DOCKER_BUILDKIT=1

# Or in daemon.json
{
  "features": {
    "buildkit": true
  }
}

# Benefits:
# - Parallel builds
# - Better caching
# - Secrets mounting
# - SSH mounting
```

### Multi-Platform Builds

```bash
# Create builder
docker buildx create --use

# Build for multiple platforms
docker buildx build \
  --platform linux/amd64,linux/arm64 \
  -t username/myapp:latest \
  --push \
  .
```

### Docker Init (New!)

Automatically creates Dockerfile and compose files:

```bash
# Initialize Docker configuration
docker init

# Follows interactive prompts
# Creates optimized Dockerfile and compose.yaml
```

---

## QUICK REFERENCE

### Essential Commands

```bash
# Images
docker build -t myapp .
docker pull nginx
docker push username/myapp
docker images
docker rmi myapp

# Containers
docker run -d -p 8080:80 --name web nginx
docker ps
docker ps -a
docker stop web
docker start web
docker rm web
docker logs -f web
docker exec -it web bash

# Volumes
docker volume create mydata
docker volume ls
docker volume rm mydata

# Networks
docker network create mynet
docker network ls
docker network rm mynet

# Compose
docker compose up -d
docker compose down
docker compose logs -f
docker compose ps

# System
docker system prune
docker system df
docker info
```

### Common Patterns

```bash
# Development environment
docker compose up

# Build and run
docker build -t myapp . && docker run -d -p 8080:80 myapp

# Clean everything
docker stop $(docker ps -aq)
docker rm $(docker ps -aq)
docker rmi $(docker images -q)
docker volume prune -f
docker network prune -f

# Debugging
docker logs -f container_name
docker exec -it container_name bash
docker inspect container_name
```

---
