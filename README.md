
# Delta Lakehouse Single-Node

Evaluation of Delta Lake ACID, Time Travel, and Schema Evolution on a constrained single-node environment (Apple M1, 8GB RAM).

## Project Structure

```text
delta-lakehouse-single-node/
├── data/
│   ├── raw/                  # Raw input data
│   ├── interim/              # Intermediate data (gitignored)
│   └── processed/            # Delta tables (gitignored)
├── notebooks/
│   ├── 01-ingestion.ipynb
│   ├── 02-merge-upsert.ipynb
│   ├── 03-time-travel-schema.ipynb
│   └── 04-resource-benchmark.ipynb
├── src/
│   ├── config.py
│   ├── data/
│   ├── features/
│   └── visualization/
├── reports/
│   ├── figures/              # Generated charts
│   └── results/              # JSON benchmark results
├── tests/
│   └── test_pipeline.py
├── docs/
│   └── index.md
├── requirements.txt
├── pyproject.toml
├── Makefile
└── README.md
```

## Environment

- Python 3.10 (Miniforge `ember_env`)
- PySpark 3.5.0
- delta-spark 3.0.0
- OpenJDK 17
- Spark master: `local[2]`
- Driver memory: 3GB
- Spark shuffle partitions: 4

## Setup

```bash
conda activate ember_env
pip install -r requirements.txt
```

Requirements file contents:

```text
pyspark==3.5.0
delta-spark==3.0.0
pandas
numpy
pyarrow
matplotlib
psutil
```

## Execution Order

1. `notebooks/01-ingestion.ipynb` — Load 200k transactions into Delta table
2. `notebooks/02-merge-upsert.ipynb` — Incremental upsert with MERGE INTO
3. `notebooks/03-time-travel-schema.ipynb` — Time travel and schema evolution
4. `notebooks/04-resource-benchmark.ipynb` — Resource measurement

Each notebook ends with `spark.stop()`. Restart the kernel before running the next notebook.

## Results Summary

### 01 — Ingestion

- 200,000 synthetic transactions loaded into Delta table
- Delta version: 0, single log file
- Columns: `transaction_id`, `customer_id`, `amount`, `transaction_date`, `status`

### 02 — Merge Upsert

- Batch: 20,000 new records + 10,000 modified records
- MERGE time: 5.32s
- Final row count: 220,000 (matched expected)
- `match: true` in validation output

### 03 — Time Travel and Schema Evolution

- History versions before accident: 2
- Version before accidental update: 1
- Completed rows restored at version 1: 183,419
- Time travel read time: 1.28s
- Schema evolution added `channel` column without full rewrite

### 04 — Resource Benchmark

| Operation | Time (s) | Memory Delta (MB) |
|-----------|----------|-------------------|
| full_read | 6.51 | -59.98 |
| filtered_read (status=completed) | 0.50 | +1.64 |
| aggregation (sum amount) | 1.76 | -1.17 |
| time_travel v3 | 0.43 | +0.44 |
| time_travel v2 | 1.08 | -13.84 |
| time_travel v1 | 0.93 | +2.00 |
| time_travel v0 | 0.85 | +0.14 |

Key observations:

- Parquet pruning makes filtered reads 13x faster than full reads.
- All time travel reads complete under 1.1s on 8GB RAM.
- Memory usage stays stable below 70MB throughout all operations.

## Key Findings

1. **ACID compliance on a single node**: Delta Lake's transaction log works correctly on a constrained environment without a cluster.
2. **MERGE performance**: Incremental upsert of 30k records completes in ~5.3s on M1 with 2 local cores.
3. **Time travel cost**: Reading any historical version costs less than 1.1s, making rollback practically free.
4. **Schema evolution**: Adding a column does not require rewriting existing Parquet files.
5. **Pruning effectiveness**: Filter predicates skip irrelevant files, giving 13x speedup over full scans.

## Reproducibility

All benchmark results are stored in `reports/results/*.json`:

```text
reports/results/
├── 01_ingestion.json
├── 02_merge_upsert.json
├── 03_time_travel_schema.json
└── 04_resource_benchmark.json
```

To reproduce, run notebooks in order after activating `ember_env`. All random seeds are fixed (`np.random.seed(42)` and `43`).

## Limitations

- Single-node setup cannot demonstrate distributed shuffle behavior.
- Benchmark memory delta is measured at the Python process level, not the JVM heap.
- Dataset is synthetic; real-world distributions may produce different pruning ratios.

## Future Work

- Compare with Apache Iceberg and Apache Hudi on the same environment.
- Add streaming ingestion with Spark Structured Streaming.
- Extend benchmark to include concurrent readers and writers.
- Measure JVM heap usage via Spark UI metrics.

## Citation

If you use this project, cite it as:

```text
Torkashvand, Saleh. (2026). Delta Lakehouse Single-Node: Evaluation of ACID, Time Travel,
and Schema Evolution on a Constrained Environment. GitHub repository.
```

## License

MIT License

Copyright (c) 2026 Saleh Torkashvand

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
