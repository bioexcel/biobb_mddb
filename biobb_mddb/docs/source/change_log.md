# Biobb MDDB changelog

## [Unreleased]

## What's new in version [5.4.1](https://github.com/bioexcel/biobb_mddb/releases/tag/v5.4.1)?

### Changes

* [CHANGE] Every block is prefixed with `mddb_` (modules, launcher functions, commands, JSON schemas and configs, e.g. `mddb_pca`) and its class with `Mddb` (e.g. `MddbPca`), to avoid conflicts with commands of other tools.
* [FIX] `mddb_input_processing` with an output topology named like the one written by the workflow (e.g. `topology.prmtop`) failed copying the file onto itself (`SameFileError`) and, without sandbox, lost the output topology when the workflow wrote it as a link to the removed input.
* [DOCS] `references.jsonld` citing the MDDB workflow.

## What's new in version [5.4.0](https://github.com/bioexcel/biobb_mddb/releases/tag/v5.4.0)?

### Changes

* [UPDATE] Update to biobb_common 5.4.0.
* [FEATURE] First release: building blocks running the [MDDB workflow](https://github.com/mmb-irb/MDDB-workflow), `input_processing` and one block per workflow analysis: `rmsd_per_residue`, `rmsds`, `tmscores`, `rmsf`, `rgyr`, `pca`, `rmsd_pairwise`, `clusters`, `distance_per_residue`, `hydrogen_bonds`, `sasa`, `energies`, `dihedral_energies`, `pockets`, `helical_parameters`, `markov`, `membrane_density`, `membrane_thickness`, `area_per_lipid`, `lipid_order`, `lipid_interactions` and `membrane_channels`.
* [FEATURE] Optional MDDB workflow inputs file (`input_inputs_filepath`) in every analysis block, to set interactions, ligands, atom selections, etc.
* [CHANGE] The analysis blocks expect the processed mmCIF structure (`.cif`) written by current MDDB workflow versions, and `input_processing` writes the output structure in mmCIF format.
* [UPDATE] mddb_workflow 0.1.15 or newer: `area_per_lipid` averages the area per lipid maps over up to 100 frames spread along the trajectory (biobb_mem 5.4.0 reads the trajectory), with the grid coordinates in Å.
* [FIX] `input_processing` runs the workflow like the analysis blocks: an input topology named like the processed one (`topology.*`) no longer makes it fail, and paths with spaces or a `filter` selection with quotes are passed correctly.
* [FIX] `input_processing` passed `-fit` when `filter` was set instead of `fit`.
* [CHANGE] With `disable_sandbox`, the blocks remove what the workflow added to the working directory and nothing else.
* [DOCS] The documented default of `container_shell_path` was `/bin/bash` instead of `/bin/bash -c`.
* [UPDATE] Python 3.11 to 3.13.
