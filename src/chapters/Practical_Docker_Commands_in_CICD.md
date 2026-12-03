## Practical Docker Commands in CI/CD

These GitHub Actions steps illustrate common Docker operations. Replace example image names, container names, and configuration with those for your project.

### Build and push an image

```yaml
- name: Build and push image
  run: |
    docker build -t registry.example.com/my-project/my-app:${{ github.sha }} .
    docker push registry.example.com/my-project/my-app:${{ github.sha }}
```

The commit SHA identifies the source revision associated with the image. Authenticate to the registry before pushing.

### Log in and log out

```yaml
- name: Log in to registry
  env:
    REGISTRY_USER: ${{ secrets.DOCKER_USERNAME }}
    REGISTRY_PASSWORD: ${{ secrets.DOCKER_PASSWORD }}
  run: printf '%s' "$REGISTRY_PASSWORD" | docker login registry.example.com -u "$REGISTRY_USER" --password-stdin
- name: Log out of registry
  if: always()
  run: docker logout registry.example.com
```

The password is passed on standard input. Avoid printing credentials in logs; a registry login action is another option. `always()` allows the logout step to run after a preceding failure.

### Run a database container

```yaml
- name: Run database
  env:
    POSTGRES_PASSWORD: ${{ secrets.POSTGRES_PASSWORD }}
  run: docker run -d -p 5432:5432 --name my-postgres -e POSTGRES_PASSWORD postgres:13
```

Use a test-only credential and wait for the database to become ready before running dependent steps.

### Pull, start, and inspect containers

```yaml
- name: Pull Node.js image
  run: docker pull node:20-alpine
- name: Start database
  run: docker start my-postgres
- name: Execute a command in a running container
  run: docker exec my-postgres psql -U postgres -c "SELECT version();"
- name: Create a network
  run: docker network create my-network
```

### Tag an image

```yaml
- name: Tag image for production
  run: docker tag registry.example.com/my-project/my-app:${{ github.sha }} registry.example.com/my-project/my-app:production
```

Push the new tag separately if it needs to be available from the registry. Consider immutable tags or digests for reproducible deployments.

### Clean up and inspect Docker

```yaml
- name: Remove dangling images
  if: always()
  run: docker image prune -f
- name: Show Docker information
  run: docker info
```

`docker system prune -f` performs broader cleanup than `docker image prune -f`. Use cleanup commands carefully on shared or self-hosted runners, where other jobs may own the resources.

### Build and push with Compose

```yaml
- name: Build and push with Compose
  run: |
    docker compose -f docker-compose.prod.yml build
    docker compose -f docker-compose.prod.yml push
```

### Copy files, create an image, and inspect it

```yaml
- name: Copy a file to a container
  run: docker cp ./config.json my-container:/app/config.json
- name: Commit container changes
  run: docker commit my-container registry.example.com/my-project/modified-container:latest
- name: Inspect an image
  run: docker buildx imagetools inspect registry.example.com/my-project/my-app:latest
```

For reproducible builds, prefer a version-controlled Dockerfile over committing changes made interactively to a container.

### Run tests or migrations in a container

```yaml
- name: Run tests in a container
  run: docker run --rm my-test-image npm test
- name: Pull and run a migration tool
  run: |
    docker pull registry.example.com/my-project/migration-tool:latest
    docker run --rm registry.example.com/my-project/migration-tool:latest --database my-database
```
