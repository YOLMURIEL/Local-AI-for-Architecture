# Methodology and limitations

## Runtime measurement

A Python client submitted 20 HTTP POST requests to the local inference endpoint. Wall-clock time was measured with Python's high-resolution performance counter around the complete request loop.

The recorded total was 16.53 seconds, or approximately 0.83 seconds per request. This includes client-side request handling, HTTP communication, server processing and response handling. It should not be described as a direct measurement of model-only latency.

## Energy tracking

CodeCarbon 3.3.3 was used to track energy during the request interval. The CSV reported:
- CPU energy: 0.000123 kWh;
- RAM energy estimate: 0.000046 kWh;
- combined reported energy: 0.000169 kWh.

The CPU energy reading used the hardware energy-counter interface available on the test machine. RAM energy was estimated by CodeCarbon rather than directly metered. The combined value is the sum reported for CPU and RAM in this run.

The tracker ran in the Python client process while the inference server ran separately. The hardware CPU energy counter measures package-level activity during the interval, not an isolated process-level energy value. Background operating-system activity and other processes may therefore contribute. Monitoring, HTTP and server overhead may also affect the interval.

No idle-baseline subtraction was performed. The result is not a measurement of total computer electricity use, and should be treated as a preliminary estimate specific to this machine and run.

## What cannot be concluded

This experiment does not demonstrate:
- that local execution uses less energy than ChatGPT or another cloud service;
- that one request here is functionally equivalent to a general-purpose AI query;
- the model's geometric or semantic accuracy;
- the energy use of training the model;
- performance on other hardware, datasets or floor-plan types.

A fair cloud comparison would require equivalent tasks and outputs, clearly defined system boundaries, repeated measurements and transparent treatment of infrastructure, idle load and uncertainty.

## Further research

Possible future work includes controlled idle baselines, repeated independent runs, ground-truth geometric evaluation, dimensional error analysis, and comparisons between local and remote execution under equivalent workloads. These are future research questions, not findings of this initial experiment.
