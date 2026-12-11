# DeepTag-Based Robotic Positioning and Metrological Evaluation

## Associated Research Article

**Data-Driven Extrinsic Calibration and Metrological Evaluation of DeepTag-Based Fiducial Position Estimation for Industrial Robot Positioning**

**Authors:** Ihtisham Ul Haq, Luigi D’Alfonso, Francesco Picariello, and Francesco Lamonaca.

**Repository maintainer and corresponding author:** Ihtisham Ul Haq

## Research Overview

This repository provides research materials, numerical results, analysis routines, and supporting documentation associated with the experimental metrological evaluation of DeepTag-based monocular vision for industrial robot positioning.

The experimental investigation was conducted using a CRS Catalyst 5 industrial manipulator, ArUco fiducial markers, a monocular RGB camera, and an OptiTrack motion-capture reference system.

The proposed methodology integrates data-driven extrinsic calibration, rigid-body reference reconstruction, spatial and temporal alignment, static positioning error evaluation, uncertainty propagation, and sensitivity analysis.

## Repository Structure

| Directory / File | Description |
|---|---|
| `data/` | Experimental summary results, numerical parameters, and measurement statistics reported in the associated research article. |
| `src/` | Reference implementation of the mathematical procedures for rigid registration, temporal alignment, positioning error evaluation, and uncertainty analysis. |
| `figures/` | Figures illustrating the experimental setup, proposed methodology, uncertainty contributions, sensitivity analysis, and temporal averaging performance. |
| `results/` | Numerical verification and consistency checks of the reported experimental results. |
| `docs/` | Supporting technical documentation and research material provenance. |
| `requirements.txt` | Python dependencies required to execute the analysis routines. |
| `README.md` | Repository overview, usage instructions, data access, and citation information. |

## Experimental Methodology

The experimental and computational framework comprises the following stages:

- Synchronized acquisition of monocular RGB images and OptiTrack reference measurements.
- Rigid-body reconstruction of reference tag-center positions.
- DeepTag-based fiducial detection and three-dimensional position estimation.
- Data-driven camera-to-OptiTrack extrinsic calibration.
- Spatial and temporal correspondence between measurement streams.
- Separation of calibration and validation observations.
- Frame-wise and temporally averaged positioning error evaluation.
- Measurement uncertainty propagation and sensitivity analysis.

## Principal Experimental Findings

The experimental results demonstrate sub-millimeter averaged static positioning agreement with the OptiTrack reference under the investigated measurement conditions.

| Performance indicator | Reported result |
|---|---:|
| Across-marker mean averaged static positioning error | 0.543 mm |
| Across-marker mean 95th-percentile error | 0.595 mm |
| Combined standard position uncertainty | 0.54 mm |
| Adopted temporal averaging window | 50 frames |
| Camera acquisition frequency | 25 fps |
| Temporal averaging duration | 2 s |

The uncertainty and sensitivity analyses characterize the influence of extrinsic calibration, imaging conditions, measurement geometry, reference positioning, marker dimensions, and temporal averaging on static positioning performance.

## Installation and Usage

Install Python 3 and the required computational dependencies:

```bash
pip install -r requirements.txt
```

Execute the numerical verification routine:

```bash
python src/check_reported.py
```

The analysis routines support position measurements expressed in millimetres and timestamps expressed in seconds. Extrinsic calibration parameters are estimated using calibration observations and subsequently applied to independent validation observations.

The shared analysis routines implement the mathematical procedures described in the associated research article.

## Data Availability

The numerical results, measurement statistics, uncertainty parameters, analysis routines, and supporting figures associated with this study are provided in this repository.

Access to the original experimental recordings, including monocular RGB video sequences and OptiTrack measurement streams, may be requested from the corresponding author.

**Corresponding author:** Ihtisham Ul Haq

**Email:** ihtisham.ulhaq@unical.it

**Institution:** Department of Computer Engineering, Modelling, Electronics and Systems Engineering (DIMES), University of Calabria, Italy.

## Citation

Researchers using the numerical results, analysis routines, or supporting research materials provided in this repository are requested to cite the associated research article:

Ihtisham Ul Haq, Luigi D’Alfonso, Francesco Picariello, and Francesco Lamonaca. *Data-Driven Extrinsic Calibration and Metrological Evaluation of DeepTag-Based Fiducial Position Estimation for Industrial Robot Positioning.*

## Acknowledgments

The authors gratefully acknowledge Robinia S.r.l.s. for supporting the industrial Ph.D. of Ihtisham Ul Haq.

## Contact

For scientific inquiries, technical discussions, and requests concerning the experimental recordings, please contact the corresponding author, Ihtisham Ul Haq.
