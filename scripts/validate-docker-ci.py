#!/usr/bin/env python3
"""Validate docker-ci implementation: Dockerfiles, compose.yaml, and CI workflow."""

import json
import sys
from pathlib import Path


def check_backend_dockerfile_nonroot():
    """Check that backend Dockerfile creates and uses a non-root user."""
    dockerfile = Path("backend/Dockerfile").read_text()
    errors = []

    # Check for non-root user creation
    if "useradd" not in dockerfile and "adduser" not in dockerfile:
        errors.append("Backend Dockerfile: missing non-root user creation (useradd/adduser)")

    # Check for USER directive running as non-root
    if "USER appuser" not in dockerfile and "USER appuser" not in dockerfile:
        errors.append("Backend Dockerfile: missing USER appuser directive")

    # Check that data directory is owned by appuser
    if "chown -R appuser:appuser" not in dockerfile:
        errors.append("Backend Dockerfile: missing chown for data directory")

    return errors


def check_frontend_dockerfile_nonroot():
    """Check that frontend Dockerfile creates and uses a non-root user."""
    dockerfile = Path("frontend/Dockerfile").read_text()
    errors = []

    # Check for non-root user creation
    if "addgroup" not in dockerfile and "adduser" not in dockerfile:
        errors.append("Frontend Dockerfile: missing non-root user creation (addgroup/adduser)")

    # Check for USER directive running as non-root
    if "USER appuser" not in dockerfile:
        errors.append("Frontend Dockerfile: missing USER appuser directive")

    return errors


def check_compose_has_keycloak_and_volumes():
    """Check that compose.yaml has Keycloak service and persistent volumes."""
    compose = Path("compose.yaml").read_text()
    errors = []

    # Check for keycloak service
    if "keycloak:" not in compose:
        errors.append("compose.yaml: missing keycloak service")
    else:
        # Check for volumes associated with keycloak
        if "keycloak-data" not in compose:
            errors.append("compose.yaml: keycloak service missing keycloak-data volume")

    # Check for persistent volumes
    if "backend-data" not in compose:
        errors.append("compose.yaml: missing backend-data volume for persistent storage")

    # Check for named volumes definition
    if "volumes:" not in compose:
        errors.append("compose.yaml: missing volumes definition")
    else:
        required_volumes = ["backend-data", "keycloak-data"]
        for vol in required_volumes:
            if vol not in compose:
                errors.append(f"compose.yaml: missing named volume '{vol}' in volumes definition")

    return errors


def check_ci_has_test_and_docker_jobs():
    """Check that CI workflow has backend/frontend test and Docker build jobs."""
    ci_file = Path(".github/workflows/ci.yml").read_text()
    errors = []

    # Check for backend test job
    if "backend-test" not in ci_file:
        errors.append("ci.yml: missing backend-test job")
    else:
        # Check it runs pytest
        if "pytest" not in ci_file:
            errors.append("ci.yml: backend-test job doesn't mention pytest")

    # Check for frontend test job
    if "frontend-test" not in ci_file:
        errors.append("ci.yml: missing frontend-test job")
    else:
        # Check it runs npm test or typecheck
        if "npm test" not in ci_file and "typecheck" not in ci_file:
            errors.append("ci.yml: frontend-test job doesn't mention npm test or typecheck")

    # Check for backend Docker build job
    if "backend-docker" not in ci_file:
        errors.append("ci.yml: missing backend-docker job")
    else:
        if "docker/build-push-action" not in ci_file:
            errors.append("ci.yml: backend-docker job doesn't use docker/build-push-action")

    # Check for frontend Docker build job
    if "frontend-docker" not in ci_file:
        errors.append("ci.yml: missing frontend-docker job")
    else:
        if "docker/build-push-action" not in ci_file:
            errors.append("ci.yml: frontend-docker job doesn't use docker/build-push-action")

    return errors


def main():
    all_errors = []

    print("Checking backend Dockerfile (non-root user)...")
    errors = check_backend_dockerfile_nonroot()
    all_errors.extend(errors)
    for e in errors:
        print(f"  FAIL: {e}")

    print("Checking frontend Dockerfile (non-root user)...")
    errors = check_frontend_dockerfile_nonroot()
    all_errors.extend(errors)
    for e in errors:
        print(f"  FAIL: {e}")

    print("Checking compose.yaml (Keycloak + volumes)...")
    errors = check_compose_has_keycloak_and_volumes()
    all_errors.extend(errors)
    for e in errors:
        print(f"  FAIL: {e}")

    print("Checking CI workflow (test + Docker jobs)...")
    errors = check_ci_has_test_and_docker_jobs()
    all_errors.extend(errors)
    for e in errors:
        print(f"  FAIL: {e}")

    if all_errors:
        print(f"\n{len(all_errors)} check(s) failed")
        return 1
    else:
        print("\nAll docker-ci checks passed!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
