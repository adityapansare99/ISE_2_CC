# Private Cloud Deployment

This repository contains scripts and configuration to deploy an OpenStack-based private cloud environment.

## Files Included

- `docker-compose.yml` - Docker Compose simulation of core OpenStack services for development/testing.
- `deploy_private_cloud.sh` - Bash script to install and configure OpenStack DevStack on Ubuntu 22.04.
- `cleanup.sh` - Bash script to stop the DevStack services and optionally remove DevStack data.

---

## Option 1: Run the Docker Compose Simulation

This option is a lightweight simulation environment using container images and is suitable for local testing.

### Prerequisites

- Docker installed
- Docker Compose installedBasic lab setup (for learning / college project)
- Linux/macOS/Windows with Docker support

### Start the stack

1. Open a terminal in this repository folder.
2. Run:

```bash
docker compose up -d
```

### Access the services

- Horizon Dashboard: `http://localhost:8080`
- Keystone: `http://localhost:5000`
- Glance: `http://localhost:9292`
- Nova: `http://localhost:8774`
- Neutron: `http://localhost:9696`
- RabbitMQ management: `http://localhost:15672`

### Stop the stack

```bash
docker compose down
```

---

## Option 2: Deploy Full DevStack on Ubuntu 22.04

This option installs OpenStack DevStack on an Ubuntu 22.04 VM. It is the recommended path for a real private cloud deployment in this assignment.

### Prerequisites

- Ubuntu 22.04 LTS
- A normal user with `sudo` privileges
- At least 8 GB RAM recommended
- At least 50 GB free disk space
- Internet connectivity

### Run the deployment

1. Open a terminal in this repository folder.
2. Make the script executable:

```bash
chmod +x deploy_private_cloud.sh
```

3. Execute the deployment script as a normal user:

```bash
./deploy_private_cloud.sh
```

> Do not run this script as `root`.

### What it does

- Checks OS compatibility and hardware resources
- Installs required packages
- Creates the `stack` user if needed
- Clones DevStack into `/opt/stack/devstack`
- Generates a DevStack `local.conf` with common OpenStack services enabled
- Runs DevStack's `stack.sh`

### After deployment

The script prints the dashboard URL and service endpoints. Typical access values are:

- Horizon Dashboard: `http://<host-ip>/dashboard`
- Username: `admin`
- Password: `admin`

You can also source the OpenStack RC file:

```bash
source /opt/stack/devstack/openrc admin admin
```

---

## Cleanup

To stop DevStack services and optionally remove all DevStack data:

1. Make the cleanup script executable:

```bash
chmod +x cleanup.sh
```

2. Run it:

```bash
./cleanup.sh
```

3. Follow the prompts to stop services, run `clean.sh`, and remove logs if desired.

---

## Notes

- `docker-compose.yml` is intended as a development/testing simulation and not a full production private cloud.
- `deploy_private_cloud.sh` is designed for Ubuntu 22.04 and uses DevStack for a complete OpenStack deployment.
- If you prefer the Docker-based option, use `docker compose up -d`; if you want the full OpenStack install, use `deploy_private_cloud.sh`.
