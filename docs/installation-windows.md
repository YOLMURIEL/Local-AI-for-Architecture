# Windows setup and local execution

This page records the environment used for the experiment. It is not a replacement for the upstream project's own installation instructions.

## Tested environment

- Windows desktop
- Python 3.11.9
- PyTorch 2.16.0+cpu
- Torchvision 0.29.2+cpu
- CairoSVG installed
- CPU inference; no GPU available
- Uvicorn local server on 127.0.0.1, port 8001

The original project was cloned separately and its Python environment was created locally. The virtual environment and model weights are not included in this repository.

## Windows notes

On this machine, the `python` command was intercepted by the Microsoft Store execution alias. The Python launcher (`py`) or the virtual environment's explicit Python executable worked instead.

CairoSVG on this Windows setup also required the GTK3 runtime.

## Activate the environment

From the directory containing the `.venv` folder, in Command Prompt:

```cmd
.venv\Scripts\activate
```

Then change into the cloned upstream project directory and follow its current installation and configuration instructions.

## Start the local server

The experiment used the upstream server application through Uvicorn, with CPU execution and port 8001:

```cmd
set BUILDINGCV_DEVICE=cpu
..\.venv\Scripts\python.exe -m uvicorn server.main:app --host 127.0.0.1 --port 8001
```

The relative path above assumes the terminal is inside the upstream project folder and the virtual environment is in its parent folder. Keep the server terminal open while sending requests.

The tested endpoint was:

```
POST http://127.0.0.1:8001/extract
```

It accepted the SVG as a multipart file upload and returned JSON. Request fields and application behavior may change upstream; consult the original repository if this command no longer matches its current version.

## Reproducibility note

Exact dependency versions, model configuration and weights should be checked against the upstream revision used for a new run. Do not assume that installing the latest upstream version will reproduce this historical experiment byte-for-byte.
