# Model and dataset

## Upstream project

This experiment uses the existing [Floorplan-to-3D repository](https://github.com/Yytsi/floorplan-to-3d). The model and implementation belong to that upstream project, not to this study.

The tested architecture is described as a ResNet-UNet with a ResNet-34 encoder. The project is associated with the CubiCasa5K dataset.

## What the workflow does

The tested pipeline takes an SVG floor plan in the format expected by the upstream application and returns polygon data for categories such as walls, doors and windows.

The output is geometric prediction data. It is not, by itself:
- a complete BIM model;
- a verified inventory of all architectural elements;
- a dimensionally validated drawing;
- a guarantee of correct topology or semantic interpretation.

## Dataset and attribution

The test input was sample 1403 from the CubiCasa5K data available in the local project environment. Dataset files and model weights are not redistributed here. Consult the [CubiCasa5K project](https://github.com/CubiCasa/CubiCasa5k) and the upstream repository for dataset access, attribution and applicable terms.

## Licensing

Check the upstream repository's current licence and the dataset's terms before reuse or redistribution. The licence of upstream code does not automatically apply to this repository's original documentation or experimental records.
