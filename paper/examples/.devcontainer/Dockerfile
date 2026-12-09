# Default launch option for GitHub CodeSpaces based on 3-jupyter development container.

FROM quay.io/jupyter/datascience-notebook:r-4.3.3@sha256:4b93f99fc05b7a4d2318bc1a25ca36083132bb9dfdf280c2e7edd7f6a3075a11

USER root

### RStudio system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        lmodern psmisc lsb-release libssl-dev libclang-dev libpq5 libtiff-dev && \
    rm -rf /tmp/library-scripts

### install RStudio server
### Stable version only available for amd64 architecture
ARG RSTUDIO_VER="2025.05.1-513"
ARG RSTUDIO_URL="https://download2.rstudio.org/server/jammy/amd64"
ARG RSTUDIO_SHA256="8e49ca68d154d5d17ae5fcc386e9c93473f9b73f6f573a1511866051e288b547"
RUN wget -q "${RSTUDIO_URL}/rstudio-server-${RSTUDIO_VER}-amd64.deb" && \
    echo "${RSTUDIO_SHA256}  rstudio-server-${RSTUDIO_VER}-amd64.deb" | sha256sum -c - && \
    apt-get install -yq --no-install-recommends ./rstudio-server-${RSTUDIO_VER}-amd64.deb && \
    rm -f ./rstudio-server-${RSTUDIO_VER}-amd64.deb && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* && \
    chmod 1777 /var/run/rstudio-server && \
    chmod 777 /etc/rstudio/rsession.conf

USER ${NB_USER}

### RStudio launch button in JupyterLab
RUN mamba install -y -c conda-forge --freeze-installed \
        jupyter-rsession-proxy=2.2.0 && \
    mamba clean --all

### Enhanced R terminal
RUN pip install radian==0.6.11

## ### Additional editing and debugging tools for optional VS Code R development
## RUN echo 'options(repos=c(CRAN="https://cloud.r-project.org"))' > ~/.Rprofile && \
##     R -q -e 'remotes::install_version("markdown", version="1.12")' && \
##     R -q -e 'remotes::install_version("languageserver", version="0.3.16")' && \
##     R -q -e 'remotes::install_version("httpgd", version="2.0.1")' && \
##     R -q -e 'remotes::install_github("ManuelHentschel/vscDebugger", ref="v0.5.2")'
