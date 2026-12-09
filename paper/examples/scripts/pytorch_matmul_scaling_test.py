"""
PyTorch Matrix Multiplication Scaling Test

Adapted from the TACC containers_at_tacc benchmark:
https://github.com/TACC/containers_at_tacc/blob/main/docs/scripts/pytorch_matmul_scaling_test.py

Modifications for the revision:
- synchronize before timing;
- use CUDA events for GPU timings;
- repeat each measurement and report the median (plus min/max);
- print precision, thread, device, and version metadata.
"""
import os
import platform
import statistics
import time

import click
import torch
from rich.console import Console
from rich.table import Table


console = Console()


def format_flops(flops):
    """Format FLOPS to an appropriate unit."""
    units = ["", "K", "M", "G", "T", "P", "E"]
    unit_index = 0
    while flops >= 1000 and unit_index < len(units) - 1:
        flops /= 1000
        unit_index += 1
    return f"{flops:.2f} {units[unit_index]}FLOPS"


def print_metadata(device):
    """Print everything needed to interpret the timings."""
    console.print("[bold blue]PyTorch Matrix Multiplication Test for Large Matrices[/bold blue]")
    console.print(f"PyTorch version: [green]{torch.__version__}[/green]")
    console.print(f"Python: [green]{platform.python_version()}[/green]")
    console.print(f"Platform: [green]{platform.platform()}[/green]")
    console.print(f"CPU: [green]{platform.processor() or 'unknown'}[/green]")
    console.print(f"CPU count: [green]{os.cpu_count()}[/green]")
    console.print(f"OMP_NUM_THREADS: [green]{os.environ.get('OMP_NUM_THREADS', 'unset')}[/green]")
    console.print(f"torch.get_num_threads(): [green]{torch.get_num_threads()}[/green]")
    console.print(f"Device: [green]{device}[/green]")
    console.print(
        "float32_matmul_precision: "
        f"[green]{torch.get_float32_matmul_precision()}[/green]"
    )
    console.print(
        "cuda.matmul.allow_tf32: "
        f"[green]{torch.backends.cuda.matmul.allow_tf32}[/green]"
    )

    if device.type == "cuda":
        props = torch.cuda.get_device_properties(0)
        console.print(f"CUDA version: [green]{torch.version.cuda}[/green]")
        console.print(f"GPU: [green]{torch.cuda.get_device_name(0)}[/green]")
        console.print(f"GPU capability: [green]{props.major}.{props.minor}[/green]")
        console.print(f"GPU memory: [green]{props.total_memory / 1024**3:.2f} GB[/green]")
        console.print(f"MIG/vGPU slice: [green]{getattr(props, 'multi_processor_count', 'unknown')} SMs[/green]")


def perform_matmul_test(size, device, repetitions):
    """Time one matrix multiplication and return a summary."""
    try:
        x = torch.rand(size, size, device=device)
        y = torch.rand(size, size, device=device)

        # Warm up, then make sure the warm-up is complete before timing.
        for _ in range(3):
            torch.matmul(x, y)
        if device.type == "cuda":
            torch.cuda.synchronize()

        timings = []
        for _ in range(repetitions):
            if device.type == "cuda":
                start = torch.cuda.Event(enable_timing=True)
                end = torch.cuda.Event(enable_timing=True)
                start.record()
                torch.matmul(x, y)
                end.record()
                torch.cuda.synchronize()
                timings.append(start.elapsed_time(end) / 1000.0)
            else:
                start = time.perf_counter()
                torch.matmul(x, y)
                timings.append(time.perf_counter() - start)

        median_time = statistics.median(timings)
        flops = 2 * size**3
        flops_per_second = flops / median_time

        return {
            "Matrix Size": size,
            "Repetitions": repetitions,
            "Median Time (s)": median_time,
            "Min Time (s)": min(timings),
            "Max Time (s)": max(timings),
            "Performance": format_flops(flops_per_second),
            "Raw FLOPS": flops_per_second,
        }
    except RuntimeError as exc:
        console.print(f"[bold red]Error: {exc}[/bold red]")
        return None


@click.command()
@click.option(
    "--sizes",
    default="2048,4096,8192",
    show_default=True,
    help="Comma-separated list of matrix sizes",
)
@click.option(
    "--gpu/--no-gpu",
    is_flag=True,
    default=True,
    show_default=True,
    help="Use GPU if available",
)
@click.option(
    "--reps",
    default=5,
    show_default=True,
    type=int,
    help="Number of timed repetitions per size",
)
def run_matmul_tests(sizes, gpu, reps):
    device = torch.device("cuda" if gpu and torch.cuda.is_available() else "cpu")
    print_metadata(device)

    size_list = [int(size.strip()) for size in sizes.split(",")]

    table = Table(title="Matrix Multiplication Test Results")
    table.add_column("Matrix Size", style="cyan")
    table.add_column("Reps", style="blue")
    table.add_column("Median Time (s)", style="yellow")
    table.add_column("Min/Max (s)", style="magenta")
    table.add_column("Performance", style="green")

    results = []
    for size in size_list:
        console.print(f"\nRunning test for matrix size: [bold]{size}x{size}[/bold]")
        result = perform_matmul_test(size, device, reps)
        if result is None:
            console.print(f"[bold red]Test failed for size {size}x{size}.[/bold red]")
            continue
        results.append(result)
        table.add_row(
            f"{result['Matrix Size']}x{result['Matrix Size']}",
            str(result["Repetitions"]),
            f"{result['Median Time (s)']:.6f}",
            f"{result['Min Time (s)']:.6f} / {result['Max Time (s)']:.6f}",
            result["Performance"],
        )

    console.print(table)

    if not results:
        console.print("[bold red]No successful tests.[/bold red]")


if __name__ == "__main__":
    run_matmul_tests()
