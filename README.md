# Local AI for Architecture

**A reproducible study of deploying and evaluating an existing AI model locally for architectural floor-plan processing.**

This repository documents a practical experiment with [Floorplan-to-3D](https://github.com/Yytsi/floorplan-to-3d), an existing open-source project for processing architectural floor plans. The aim is to record the deployment process, local CPU execution, output and a preliminary energy measurement.

> **Scope and attribution:** This is a study of an existing model and codebase. It does not claim authorship, training or development of the original model. No new model is trained in this experiment.

## Why this study?

Architecture increasingly uses AI services that rely on remote infrastructure. For some well-defined tasks, a specialised model may be sufficient and may be run locally. This experiment explores that possibility in a transparent, reproducible way.

The study records:
- how to set up and run an existing floor-plan model locally on Windows;
- the input format and the geometric output returned by the model;
- execution time over repeated requests;
- a preliminary estimate of CPU and RAM energy using CodeCarbon;
- limitations that must be addressed before making performance or sustainability claims.

It does **not** establish that local inference is always more efficient than cloud inference, or that this model is more accurate than other approaches.

## Model and task

The upstream project is [Yytsi/floorplan-to-3d](https://github.com/Yytsi/floorplan-to-3d). The implementation uses a ResNet-UNet architecture with a ResNet-34 encoder and is associated with the CubiCasa5K floor-plan dataset.

The tested workflow accepts an SVG in the format expected by the project and returns polygon data for classes including walls, doors and windows. It should not be interpreted as a complete BIM model, a general-purpose image-to-3D system or a validated semantic understanding of a building.

Please consult the upstream repository for its code, model, dataset and licensing terms. This repository does not redistribute upstream source code, model weights or dataset files.

## Experiment snapshot

**Test case:** CubiCasa5K sample 1403  
**Date:** 24 December 2026  
**Execution:** Windows, CPU only (no GPU)  
**Input:** `model.svg`  
**Output:** JSON containing canvas information and polygons

| Metric | Recorded result |
|---|---:|
| Canvas | 512 × 512 px |
| Wall polygons returned | 9 |
| Door polygons returned | 10 |
| Window polygons returned | 7 |
| Total polygons returned | 26 |
| Repeated requests | 20 |
| Total elapsed time | 16.53 s |
| Mean elapsed time per request | 0.83 s |
| CodeCarbon CPU energy | 0.000123 kWh |
| CodeCarbon RAM energy estimate | 0.000046 kWh |
| Combined reported energy | 0.000169 kWh |
| Combined reported energy per request | 0.00845 Wh |

The polygon counts describe the model output; they are not a ground-truth count of architectural elements and do not demonstrate detection accuracy.

The numerical summary is available as [experiment-1403-summary.csv](results/experiment-1403-summary.csv). It is an aggregated summary transcribed from the recorded run, **not the original raw CodeCarbon output file**.

## Preliminary energy measurement

Energy was tracked with [CodeCarbon](https://codecarbon.io/) while 20 HTTP requests were sent to the locally running inference server.

The CPU energy value was obtained through the available hardware energy-counter interface. RAM energy is estimated by CodeCarbon. The measurement covers the request interval and can include background system activity, server overhead, HTTP communication and monitoring overhead. It is not an isolated measurement of model computation or total computer electricity use.

The reported combined value is therefore a preliminary, machine- and run-specific estimate. It should not be compared directly with a cloud AI query or a ChatGPT interaction: the tasks, hardware boundaries, infrastructure and measurement methods are not equivalent.

## Reproducibility

The repository documents the environment, installation, execution and measurement procedure, together with the experiment's limitations. See:
- [Model and dataset](docs/model-and-dataset.md)
- [Windows installation](docs/installation-windows.md)
- [Experiment 1403](docs/experiment-1403.md)
- [Methodology and limitations](docs/methodology-and-limitations.md)
- [Measurement script](scripts/measure_inference.py)

## Limitations and next steps

This is an initial technical study, not a benchmark. It does not yet include:
- a ground-truth evaluation of geometric or semantic accuracy;
- a controlled idle-baseline subtraction or a statistically robust series of independent runs;
- an equivalent cloud workload measured under comparable system boundaries;
- a complete BIM reconstruction or validation against professional project requirements.

Further work may investigate geometry, dimensional accuracy, interoperability and more rigorous energy evaluation. These are future research directions, not results claimed by this repository.

## Acknowledgements

Credit for the original implementation belongs to the upstream authors of [Floorplan-to-3D](https://github.com/Yytsi/floorplan-to-3d) and the creators of the [CubiCasa5K dataset](https://github.com/CubiCasa/CubiCasa5k). Please consult their respective repositories for attribution and licensing information.
