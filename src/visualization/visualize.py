# src/visualization/visualize.py
import json
import os
import matplotlib.pyplot as plt

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "reports", "results")
FIGURES_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "reports", "figures")


def plot_benchmark():
    with open(os.path.join(RESULTS_DIR, "04_resource_benchmark.json")) as f:
        data = json.load(f)

    ops = [b["operation"] for b in data["benchmarks"]]
    times = [b["time_sec"] for b in data["benchmarks"]]

    os.makedirs(FIGURES_DIR, exist_ok=True)
    plt.figure(figsize=(10, 6))
    plt.barh(ops, times)
    plt.xlabel("Time (seconds)")
    plt.title("Delta Lake Operations on Apple M1 (8GB RAM)")
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "benchmark_times.png"), dpi=150)
    plt.close()
    print("Saved benchmark_times.png")


if __name__ == "__main__":
    plot_benchmark()