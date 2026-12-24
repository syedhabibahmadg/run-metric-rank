# Run Metric Rank

Rank experiment runs from a local CSV export. Use Python 3.10 or later, with no dependencies.

    python -B rank_runs.py sample.csv loss

The example lists candidate (0.17) before baseline (0.23). Use --maximize for metrics where higher is better. The CSV needs a unique run_id column and the named metric column. Run IDs must be distinct and metrics must be finite decimal numbers. Ties keep their input order. The result is CSV suitable for a shell pipeline.

Run tests with python -B -m unittest -v.
