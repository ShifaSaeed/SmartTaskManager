
# Official Docker CLI image
FROM docker:cli AS docker-cli

# Jenkins image
FROM jenkins/jenkins:lts-jdk17

USER root

# Copy Docker CLI into Jenkins
COPY --from=docker-cli /usr/local/bin/docker /usr/local/bin/docker

# Install curl and Docker Compose plugin
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    mkdir -p /usr/local/lib/docker/cli-plugins && \
    curl -fSL https://github.com/docker/compose/releases/download/v2.39.4/docker-compose-linux-x86_64 \
    -o /usr/local/lib/docker/cli-plugins/docker-compose && \
    chmod +x /usr/local/lib/docker/cli-plugins/docker-compose && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Give Jenkins access to Docker socket
RUN usermod -aG root jenkins

USER jenkins

USER jenkins
