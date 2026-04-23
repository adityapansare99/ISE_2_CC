# Private Cloud Deployment Report

## Project Overview

This project is a private cloud deployment assignment that demonstrates two deployment options:

1. `docker-compose.yml` - a Docker Compose based simulation of core OpenStack services for local testing.
2. `deploy_private_cloud.sh` - an Ubuntu 22.04 DevStack deployment script for a more complete OpenStack private cloud.

The project also includes `cleanup.sh` to stop DevStack services and optionally remove deployment data.

## Team Members and Roles

- Nikhil God — PRN 23510078
  - Role: Lead deployment and DevStack configuration.
  - Contribution: Wrote `deploy_private_cloud.sh`, `cleanup.sh`, and deployment logic.

- Aditya Pansare — PRN 23510080
  - Role: Project integration and documentation.
  - Contribution: Added `docker-compose.yml` support and created `README.md`.

- Onkar Rane — PRN 23510086
  - Role: Service orchestration and testing.
  - Contribution: Verified Docker Compose service definitions and networking.

- Samruddhi Gavrai — PRN 23510085
  - Role: QA and validation.
  - Contribution: Tested deployment scripts and documented run instructions.

- Dhanshree Maid — PRN 23510088
  - Role: Environment setup and compatibility checks.
  - Contribution: Ensured Ubuntu compatibility and system checks in `deploy_private_cloud.sh`.

- Kedar Dhotre — PRN 23510090
  - Role: Cleanup and maintenance.
  - Contribution: Created and tested `cleanup.sh` for safely stopping services.

## Code Summary

### `docker-compose.yml`
- Defines a simulated OpenStack environment using Docker containers.
- Includes services:
  - Keystone (identity service)
  - Glance (image service)
  - Nova (compute service)
  - Neutron (networking service)
  - Horizon (dashboard)
  - MariaDB (database backend)
  - RabbitMQ (message queue)
- Uses `openstackhelm` images and exposes service ports for local access.

### `deploy_private_cloud.sh`
- Bash script for installing OpenStack DevStack on Ubuntu 22.04.
- Performs:
  - OS and resource checks
  - dependency installation
  - creation of the `stack` user
  - DevStack clone and configuration
  - generation of `local.conf`
  - running `stack.sh`
- Prints the final dashboard URL and available service endpoints.

### `cleanup.sh`
- Stops DevStack services using `unstack.sh`.
- Optionally runs `clean.sh` to remove all DevStack data.
- Offers users a prompt to remove log files under `/opt/stack/logs`.

### `README.md`
- Contains step-by-step instructions for both deployment methods.
- Describes prerequisites, run commands, and cleanup procedures.

## How to Run

### Docker Compose Deployment

```bash
docker compose up -d
```

### Ubuntu DevStack Deployment

```bash
chmod +x deploy_private_cloud.sh
./deploy_private_cloud.sh
```

### Cleanup

```bash
chmod +x cleanup.sh
./cleanup.sh
```

## Notes

- The Docker Compose setup is useful for development and quick testing.
- The Ubuntu DevStack path is recommended for a full private cloud deployment.
- Default credentials for the dashboard are `admin` / `admin`.
