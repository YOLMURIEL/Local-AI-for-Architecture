# Experiment 1403

## Purpose

Record one practical test of local inference using the existing Floorplan-to-3D project. The experiment was run on 24 December 2026.

## Input and execution

- Dataset sample: CubiCasa5K sample 1403
- Input file: `model.svg`
- Canvas reported by the output: 512 × 512 pixels
- Server: local Uvicorn application at `127.0.0.1:8001`
- Device: CPU; no GPU
- Repeated requests: 20

The SVG was submitted to the local `/extract` endpoint. The application returned JSON containing canvas information, a content rectangle and polygon coordinates.

## Output summary

| Output category | Polygons returned |
|---|---:|
| Walls | 9 |
| Doors | 10 |
| Windows | 7 |
| **Total** | **26** |

The returned content rectangle was `[71, 0, 369, 512]`.

These numbers count polygons in the model output. They are not verified ground-truth element counts and should not be read as an accuracy score.

## Runtime

| Measurement | Result |
|---|---:|
| 20 requests, total elapsed time | 16.535131 seconds |
| Mean elapsed time per request | 0.82675655 seconds |

Elapsed time was measured around the sequence of HTTP requests from a Python client. It therefore includes request/response overhead and is not a pure measurement of neural-network execution time.

## Energy record

CodeCarbon 3.3.3 reported the following for the measured interval:

| Metric | Result |
|---|---:|
| CPU energy | 0.000123 kWh |
| RAM energy estimate | 0.000046 kWh |
| Combined reported energy | 0.000169 kWh |
| Combined reported energy divided by 20 requests | 0.00845 Wh/request |

A machine-readable aggregated summary is available in [experiment-1403-summary.csv](../results/experiment-1403-summary.csv). This is a summary of the recorded values, not the original raw CodeCarbon CSV.

See [methodology and limitations](methodology-and-limitations.md) before interpreting these values.

## Interpretation

This run demonstrates that the tested workflow could be deployed and invoked locally on CPU hardware. It does not establish geometric accuracy, generalisation to arbitrary plans, energy savings against a cloud service or suitability for production design workflows.
