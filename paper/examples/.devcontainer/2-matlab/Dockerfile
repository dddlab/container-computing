FROM docker.io/mathworks/matlab:r2024b@sha256:8fb39d88f1b40b27af16895b5a7f9834bcbc2a40af7f8f55155fe25e1d8eec22

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends git && \
    rm -rf /var/lib/apt/lists/*

RUN pipx install --force matlab-proxy==0.36.0 && \
    pipx inject --include-apps --include-deps \
      matlab-proxy jupyter-matlab-proxy==0.21.0 jupyterlab==4.6.6
