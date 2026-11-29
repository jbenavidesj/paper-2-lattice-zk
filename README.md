# Paper 2 — Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions

**Researcher:** Juan Benavides J.  
**Research area:** Applied Cryptography and Cybersecurity  
**Repository role:** Complementary research paper; not the central doctoral-dissertation repository.

## Overview

This repository contains the source materials, finite-instance experiments, canonical data, and validation records for the complementary paper **“Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions.”**

The paper studies weighted compatibility statistics for pairs of integer difference vectors subject to a modular linear constraint. It compares direct compatibility enumeration with modular image aggregation under finite-support conditions.

The computational study uses the parameter set (q=17), (R=2), eight three-bit messages, 28 unordered message pairs, and four configurations, yielding 112 configuration–pair records. The two computational methods agree on all 112 reported records. These finite-instance results establish computational consistency for the tested data; they are not a cryptographic security proof or a universal performance claim.

## Repository contents

The canonical paper materials are organized under `Paper2-ADCE/`:

- **Experimental and mathematical documentation:** [Paper2-ADCE/README.md](Paper2-ADCE/README.md)
- **Integrated IEEEtran manuscript source:** [Paper2_ADCE_main.tex](Paper2-ADCE/manuscript/Paper2_ADCE_main.tex)
- **Canonical experimental dataset:** [experiment_data.csv](Paper2-ADCE/experiments/experiment_data.csv)
- **SageMath validation script:** [sagecell_full_validation.sage](Paper2-ADCE/experiments/sagecell_full_validation.sage)
- **Validation and audit reports:** [validation directory](Paper2-ADCE/validation/)

The detailed README documents the experiment parameters, data provenance, validation scope, and reproduction instructions.

## Relationship to the doctoral research project

This repository is maintained as a **complementary publication** and is separate from the central doctoral research repository.

The doctoral project is maintained at:

[https://github.com/jbenavidesj/lattice-fhe-ppml](https://github.com/jbenavidesj/lattice-fhe-ppml)

The two repositories have separate GitHub repository identities and separate purposes. No Paper 2 files are represented as doctoral-project source code.

## Scope and reproducibility

The experimental data and validation reports document the specified finite-instance computation. The manuscript itself notes that the comparisons are descriptive and that the results do not constitute a cryptographic security proof or a universal performance claim.
