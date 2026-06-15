# Pepkio Molecular Mass Converter

Container image for the Pepkio mol-mass-converter CLI—OD₂₆₀, mass, molar, batch, and purity conversions via the hosted API.

# What It Does

The image runs `pepkio-mol-mass-converter`, a client for the Pepkio Molecular Mass Converter REST API. Submit manifest-defined inputs for converter (bidirectional anchor-field conversion), batch (NanoDrop CSV), or purity (A260/A280 interpretation) across dsDNA, ssDNA, ssRNA, and protein; receive structured results, warnings, and shareable run permalinks.

Typical workflows include OD₂₆₀ to ng/µL conversion for library prep, protein mg/mL to µM for assay setup, multi-sample NanoDrop batch QC, and purity flag checks in CI. Calculator logic runs on Pepkio servers; provide a network connection and API key for `run` commands.

# Features

- Three modes: `converter`, `batch`, `purity`
- Molecule types: dsDNA, ssDNA, ssRNA, protein
- Optional `sequence` for nearest-neighbor extinction; `length_bp` or `mw_kda`
- Named manifest examples (`dsdna_od1_1000bp`, `bsa_1mg_ml`, `purity_dsdna_clean`, `batch_three_rows`)
- Manifest inspection without an API key

# Quick Start

```bash
docker pull pepkio/mol-mass-converter:
docker run --rm -e PEPKIO_API_KEY="your-key" pepkio/mol-mass-converter: \
  pepkio-mol-mass-converter run --example dsdna_od1_1000bp
```

Manifest only (no API key):

```bash
docker run --rm pepkio/mol-mass-converter: \
  pepkio-mol-mass-converter manifest --examples
```

Set `PEPKIO_API_BASE_URL` to override the API host (default: `https://tools.pepkio.com`). Create an API key with **tools:run** scope at https://www.pepkio.com/account/api-keys.

# Quick Example

```bash
docker run --rm -e PEPKIO_API_KEY="$PEPKIO_API_KEY" pepkio/mol-mass-converter: \
  pepkio-mol-mass-converter run --example bsa_1mg_ml
```

# Typical Use Cases

- OD₂₆₀ to ng/µL and nM conversion in reproducible container environments
- Protein mg/mL to µM batch conversion for assay pipelines
- NanoDrop CSV batch processing in CI or workflow runners
- A260/A280 purity checks in deployment smoke tests
- Fixed-environment runners without local Python installs

# Scientific Background

Converter mode populates related units from `anchor_field` + `anchor_value`. Nucleic acids use `length_bp` or optional `sequence` for extinction. Protein requires `mw_kda`. Batch mode parses `csv_text` (up to 96 rows). Purity mode returns ratio and flag fields from absorbance inputs.

# Web Application

For researchers who prefer a graphical interface, an interactive web version is available.

Web Application: https://www.pepkio.com/tools/mol-mass-converter

The web UI adds paste-with-units input, sequence extinction badges, batch mode for up to 96 NanoDrop rows, a Purity tab, a Dilution Advisor, CSV export, and browser calculation history.

# Documentation and Resources

GitHub Repository (source and Dockerfile): https://github.com/pepkio/pepkio-mol-mass-converter

Web Application: https://www.pepkio.com/tools/mol-mass-converter

# About Pepkio

Pepkio (https://www.pepkio.com/) develops software tools and bioinformatics solutions for life science researchers, including laboratory calculators and analysis services (https://www.pepkio.com/cro).
