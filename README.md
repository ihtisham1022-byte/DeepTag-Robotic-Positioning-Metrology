# DeepTag robotic positioning metrology

Research authors: Ihtisham Ul Haq, Luigi D’Alfonso, Francesco Picariello and Francesco Lamonaca.

Associated study: Data-Driven Extrinsic Calibration and Metrological Evaluation of DeepTag-Based Fiducial Position Estimation for Industrial Robot Positioning.

## Release status
This is a preliminary repository package, not a complete experimental dataset. `data/reported` contains values transcribed from manuscript Tables 1, 3–6, not raw observations. Table 2 defines symbols. Figures are copied from the supplied manuscript archive and should be checked against the submitted version and cleared for redistribution. `src/analysis.py` is a newly prepared reference implementation of selected equations, not the original experimental software. No experimental samples have been synthesized. Full reproduction requires the original recordings, calibration files, split manifest, model configuration, uncertainty coefficients and original scripts. No claim of independent validation of the reported results is made.

## Quick start
Install Python 3 and `pip install -r requirements.txt`. Run `python src/check_reported.py` to check arithmetic on published rounded summaries. The rounded uncertainty contributions may not reproduce the reported budget exactly. The analysis functions accept positions in millimetres and timestamps in seconds; fit the transform on calibration observations only and apply it unchanged to held-out validation observations. The original split and timestamps must be supplied before experimental reproduction.

## Ownership and citation
Intended repository maintainer: Ihtisham Ul Haq. Repository ownership is established by uploading through the maintainer’s GitHub account. Obtain all co-author and data-owner permissions before public release. No license or DOI has been assigned. Cite the associated manuscript and the eventual archived dataset release.
