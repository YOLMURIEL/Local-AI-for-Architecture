"""Measure a sequence of local floor-plan inference requests with CodeCarbon.

Run from an environment where requests and codecarbon are installed:
    python scripts/measure_inference.py path/to/model.svg --count 20

Start the upstream inference server separately before running this script.
"""
import argparse
import time
from pathlib import Path

import requests
from codecarbon import EmissionsTracker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path, help="Path to the SVG input file")
    parser.add_argument("--url", default="http://127.0.0.1:8001/extract")
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--output", default="codecarbon_inference.csv")
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count must be at least 1")
    if not args.svg.is_file():
        parser.error(f"SVG file not found: {args.svg}")

    svg_data = args.svg.read_bytes()
    tracker = EmissionsTracker(
        project_name="local_floorplan_inference",
        output_file=args.output,
        log_level="error",
        measure_power_secs=1,
    )

    tracker.start()
    start = time.perf_counter()
    try:
        for _ in range(args.count):
            response = requests.post(
                args.url,
                files={"svg": (args.svg.name, svg_data, "image/svg+xml")},
                timeout=300,
            )
            response.raise_for_status()
    finally:
        elapsed = time.perf_counter() - start
        tracker.stop()

    print(f"Requests completed: {args.count}")
    print(f"Total elapsed time: {elapsed:.2f} seconds")
    print(f"Mean elapsed time: {elapsed / args.count:.4f} seconds/request")
    print(f"CodeCarbon output: {args.output}")
    print("Interpret energy values with the limitations documented in docs/methodology-and-limitations.md.")


if __name__ == "__main__":
    main()
