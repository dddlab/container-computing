# Supplement for “Container-driven Reproducible Research with Development Containers”

<p align="center">
    <a href="https://github.com/dddlab/container-computing/actions/workflows/build-images.yml">
        <img alt="Container Build Status" src="https://img.shields.io/github/actions/workflow/status/dddlab/container-computing/build-images.yml?style=flat-square&logo=docsdotrs&label=Container%20Builds">
    </a>
    <a href="https://github.com/dddlab/container-computing/actions/workflows/compile-paper.yml">
        <img alt="LaTeX Source Compliation Status" src="https://img.shields.io/github/actions/workflow/status/dddlab/container-computing/compile-paper.yml?style=flat-square&logo=LaTeX&label=LaTeX%20Compliation">
    </a>
    <br>
    <a href="https://doi.org/10.5281/zenodo.17095774">
        <img alt="Zenodo Concept DOI Link" src="https://img.shields.io/badge/10.5281%2Fzenodo.17095774-1682D4?style=flat-square&logo=Zenodo&logoColor=white&logoSize=auto">
    </a>
</p>

The following repository contains a number of example Docker based [Development Containers](https://containers.dev/) from our paper. All containers are listed under the `.devcontainer` directory. Along with these containers is a SLURM script. Also included are GitHub Actions for building and testing images and compiling the paper PDF. Here is a summary of each example and the systems that they can be run on:

| Resource Name | Description | Compatible System |
| --- | --- | --- |
| [`1-minimal`](./.devcontainer/1-minimal/) | [`devcontainer.json`](./.devcontainer/1-minimal/devcontainer.json) for a minimal Ubuntu-based image. No Dockerfile is required since a pre-specified image is used. | Any system using Docker container engine |
| [`2-matlab`](./.devcontainer/2-matlab/) | [`Dockerfile`](./.devcontainer/2-matlab/Dockerfile) and [`devcontainer.json`](./.devcontainer/2-matlab/devcontainer.json) for a Matlab-based container image. | Any system using Docker container engine |
| [`3-jupyter`](./.devcontainer/3-jupyter/) | [`Dockerfile`](./.devcontainer/3-jupyter/Dockerfile) and [`devcontainer.json`](./.devcontainer/3-jupyter/devcontainer.json) for a Jupyter-based container image. | Any system using Docker container engine |
| [`4-gpu`](./.devcontainer/4-gpu/) | [`devcontainer.json`](./.devcontainer/4-gpu/devcontainer.json) for a NVIDIA GPU container image. No Dockerfile is required since a pre-specified image is used. Additional run arguments are passed to activate the NVIDIA runtime and select the desired GPUs. | Any system using Docker container engine with a CUDA 13 enabled NVIDIA GPU |
| [`5-gui`](./.devcontainer/5-gui/) | GUI in [`devcontainer.json`](./.devcontainer/5-gui/devcontainer.json) as described in Kraut (2024). No Dockerfile is required since a pre-specified image is used. Enables an interactive Ubuntu desktop for container interaction without a terminal. | Any system using Docker container engine |
| [`slurm-gpu.sh`](./scripts/slurm-gpu.sh) | Using a Docker image as an Apptainer-compatible container via a typical SLURM script. | [TACC Stampede3 cluster](https://tacc.utexas.edu/systems/stampede3/) |
| [`build-images.yml`](./.github/workflows/build-images.yml) | Builds and verifies a matrix of devcontainer images. Is triggered on detected changes and on GitHub release. GitHub releases trigger GitHub Container Repository upload. | GitHub Actions |
| [`compile-paper.yml`](./.github/workflows/compile-paper.yml) | Compiles latest manuscript's changes into a PDF by copying repository's scripts and running `make`. Is triggered on detected changes and on GitHub release for verification. | GitHub Actions |
| [`.zenodo.json`](./.zenodo.json) | Metadata used for Zenodo-GitHub archiving integration. Is used to describe the Zenodo deposit for this repository when a GitHub release occurs. | Zenodo Metadata |

> [!NOTE]
> Our interactive examples were tested on a limited set of Linux hosts, and the remote, Codespaces, and HPC workflows reflect our experience rather than an exhaustive validation. Benchmark figures are illustrative for one image, precision setting, and machine. Logs for all examples can be found under [`logs/`](./logs/).

## Usage

Before using this, you must have [Visual Studio Code](https://code.visualstudio.com/) (VS Code) and the [Dev Container extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) downloaded and installed. Additionally, the latest version of [Docker Desktop](https://docs.docker.com/get-started/get-docker/) or [Docker Engine](https://docs.docker.com/engine/install/) is required to run this on a local machine. For more information on system requirements, [jump to the next section](./README.md#development-container-system-requirements). 

GitHub Codespaces is an alternative option for simpler testing and can be launched via the "Code" dropdown menu in this repository:

<p align="center">
    <img alt="GitHub Codespaces launch option" src="./imgs/image.png" width="40%">
</p>

> [!NOTE]
> Multiple container profiles used in this repository are not supported by GitHub Codespaces and therefore are only compatible with VS Code. *There is a default container that follows `./.devcontainer/3-jupyter` schema that will launch if using Codespaces.*


1. Clone the repository on your desired system:

```sh
git clone git@github.com:dddlab/container-computing.git
```

2. Open the cloned folder using VS Code.

3. Using the "Remote Window" interface, select "Reopen in Container":

<p align="center">
    <img alt='Image of VS Code "Remote Window" button' src="imgs/image-1.png">
</p>

<p align="center">
    <img alt='"Remote Window" with option to "Reopen in Container"' src="imgs/image-2.png">
</p>

4. Select the desired container to build:

<p align="center">
    <img alt="Selection of available devcontainers" src="imgs/image-3.png">
</p>

5. If you wish to run the SLURM script, simply schedule it to be run by scheduling `slurm-gpu.sh` on a compatible system. 

## Development Container System Requirements

The development container documentation's [system requirements](https://code.visualstudio.com/docs/devcontainers/containers#_system-requirements) section is replicated here for convenience.

### Local / Remote Host

You can use Docker with the Dev Containers extension in a few ways, including:
- Docker installed locally.
- Docker installed on a remote environment.
- Other Docker-compliant CLIs, installed locally or remotely. (While other CLIs may work, they are not officially supported.)

Below are some specific ways you can configure Docker on a local or remote host:
- **Windows:** Docker Desktop 2.0+ on Windows 10 Pro/Enterprise. Windows 10 Home (2004+) requires Docker Desktop 2.3+ and the WSL 2 back-end. (Docker Toolbox is not supported. Windows container images are not supported.)
- **macOS:** Docker Desktop 2.0+.
- **Linux:** Docker CE/EE 18.06+ and Docker Compose 1.21+. (The Ubuntu snap package is not supported.)
- **Remote hosts:** 1 GB RAM is required, but at least 2 GB RAM and a 2-core CPU is recommended.

### Containers

- x86_64 / ARMv7l (AArch32) / ARMv8l (AArch64) Debian 9+, Ubuntu 16.04+, CentOS / RHEL 7+
- x86_64 Alpine Linux 3.9+

Other `glibc`-based Linux containers may work if they have the required Linux prerequisites.

### Installation

To get started, follow these steps:

1. Install and configure Docker for your operating system, using one of the paths below or an alternative Docker option, like Docker on a remote host or a Docker-compliant CLI.
   - **Windows / macOS:**
     1. Install Docker Desktop for Windows/Mac.
     2. If you are using WSL 2 on Windows, ensure the WSL 2 back-end is enabled: Right-click on the Docker taskbar item and select *Settings*. Check *Use the WSL 2 based engine* and verify your distribution is enabled under *Resources > WSL Integration*.
     3. When not using the WSL 2 back-end, right-click on the Docker taskbar item, select *Settings*, and update *Resources > File Sharing* with any locations your source code is kept.
   - **Linux:**
     1. Follow the official install instructions for Docker CE/EE for your distribution. If you are using Docker Compose, follow the Docker Compose directions as well.
     2. Add your user to the `docker` group by using a terminal to run: `sudo usermod -aG docker $USER`
     3. Sign out and back in again so your changes take effect.
2. Install Visual Studio Code or Visual Studio Code Insiders.
3. Install the Dev Containers extension. If you plan to work with other remote extensions in VS Code, you may choose to install the Remote Development extension pack.

---

## High Performance Computing (HPC) Usage Examples & Results

The Docker image, `nvcr.io/nvidia/pytorch:25.08-py3`, was used to test the performance of two systems' scaling test code [`pytorch_matmul_scaling_test.py`](./scripts/pytorch_matmul_scaling_test.py) from [Texas Advanced Computing Center's (TACC) repository](https://github.com/TACC/containers_at_tacc). One is a virtual machine (VM) on [Jetstream2](https://jetstream-cloud.org/) at Indiana University with an NVIDIA A100 and the other is a SLURM based HPC on [Stampede3](https://tacc.utexas.edu/systems/stampede3/) with an NVIDIA H100. Here are the commands to run the images on each respective system:

### VM and SLURM Instructions

#### Jetstream2:

1. Select the provided Ubuntu 24.04 image using [Jetstream2](https://docs.jetstream-cloud.org/getting-started/first-instance/)'s interface.
1. Select `g3.xl` GPU flavor (requires GPU allocation).
1. Let the VM perform initial setup.
1. Connect to the VM using the "Remote Window" interface by selecting "Connect Current Window to Host...":

<p align="center">
    <img alt='Image of VS Code "Remote Window" button' src="imgs/image-1.png">
</p>

5. Follow the steps under **Usage** and select 4-gpu when building a container.
1. Run the following commands in terminal once the repository is cloned and you're inside it's container:

```sh
cd scripts/
python pytorch_matmul_scaling_test.py --no-gpu
python pytorch_matmul_scaling_test.py
```

#### TACC Stampede3:

1. Connect to a login node for [Stampede3](https://docs.tacc.utexas.edu/hpc/stampede3/#access-ssh) using the "Remote Window" interface by selecting "Connect Current Window to Host...":

<p align="center">
    <img alt='Image of VS Code "Remote Window" button' src="imgs/image-1.png">
</p>

2. Follow step 1 under **Usage** to clone the repository.

3. Run the following commands in terminal in order to switch to the temporary scratch directory, copy the necessary run scripts from cloned repository, load Apptainer, pull the necessary Docker image and convert it to an Apptainer compaitible one, and finally queue the job:

```sh
cd $SCRATCH
cp ~/container-computing/scripts/slurm-gpu.sh ./
cp ~/container-computing/scripts/pytorch_matmul_scaling_test.py ./
sbatch slurm-gpu.sh
squeue -u $USER # View status of current jobs
```

The Docker image is pulled and converted into an Apptainer image which is then used in by the [SLURM script](./scripts/slurm-gpu.sh) to execute the benchmark test. 

### Results

The PyTorch Matrix Multiplication Benchmark is performed over n=5 runs over square matrices sized 2048, 4096, and 8192. The results are as follows:

  System       | Device | Device Model                        | Matrix Size   | Median Time (s) | Performance        |
 |-------------|--------|-------------------------------------|---------------|-----------------|--------------------|
 | Jetstream2  | CPU    | AMD EPYC Milan 7713 (32 vCPU)       | 2048 × 2048   | 0.008079        | 2.13 TFLOPS        |
 |             |        |                                     | 4096 × 4096   | 0.079327        | 1.73 TFLOPS        |
 |             |        |                                     | 8192 × 8192   | 0.652117        | 1.69 TFLOPS        |
 | Stampede3   | CPU    | Intel Xeon Platinum 8468 (2x48 CPU) | 2048 × 2048   | 0.001673        | 10.27 TFLOPS       |
 |             |        |                                     | 4096 × 4096   | 0.016260        | 8.45 TFLOPS        |
 |             |        |                                     | 8192 × 8192   | 0.105776        | 10.39 TFLOPS       |
 | Jetstream2  | GPU    | NVIDIA A100 SXM4 40GB               | 2048 × 2048   | 0.000241        | 71.39 TFLOPS       |
 |             |        |                                     | 4096 × 4096   | 0.001320        | 104.13 TFLOPS      |
 |             |        |                                     | 8192 × 8192   | 0.009625        | 114.24 TFLOPS      |
 | Stampede3   | GPU    | NVIDIA H100 SXM5 96GB               | 2048 × 2048   | 0.000066        | 260.62 TFLOPS      |
 |             |        |                                     | 4096 × 4096   | 0.000353        | 389.64 TFLOPS      |
 |             |        |                                     | 8192 × 8192   | 0.002497        | 440.32 TFLOPS      |
