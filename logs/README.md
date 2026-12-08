# Run logs

Each file is the raw output of one build-and-run command. No host preamble.

- `1-minimal.log` : pinned Ubuntu image pulled, `uname -a` executed
- `2-matlab.log` : MATLAB image built, `matlab -batch "disp(version)"` attempted, tested MATLAB license input manually.
- `3-jupyter.log` : Jupyter image built, `radian --version` and `R --version`
- `4-gpu.log` : pinned PyTorch image pulled, `nvidia-smi` queried
- `5-gui.log` : GUI features built, `vncserver --version`
- `jetstream2-benchmark.log` : CPU and GPU matrix multiplication runs on Jetstream2
- `stampede3-benchmark.log` : CPU and GPU matrix multiplication runs on Stampede3

Generated on Jetstream2 (`container-paper-xl`) with Docker 29.1.3 and devcontainer CLI 0.80.0 and on Stampede3 with Apptainer 1.4.1
