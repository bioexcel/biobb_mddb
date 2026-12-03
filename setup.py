import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="biobb_mddb",
    version="5.4.1",
    author="Biobb developers",
    author_email="your@email.com",
    description="Biobb_mddb is a set of tools to work with MD simulations for and from MDDB sources.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    keywords="Bioinformatics Workflows BioExcel Compatibility",
    url="https://github.com/bioexcel/biobb_mddb",
    project_urls={
        "Documentation": "http://biobb-mddb.readthedocs.io/en/latest/",
        "Bioexcel": "https://bioexcel.eu/"
    },
    packages=setuptools.find_packages(exclude=['docs', 'test']),
    package_data={'biobb_mddb': ['py.typed']},
    install_requires=['biobb_common==5.4.0'],
    python_requires='>=3.11',
    entry_points={
        "console_scripts": [
            "mddb_area_per_lipid = biobb_mddb.workflow.mddb_area_per_lipid:MddbAreaPerLipid.main",
            "mddb_clusters = biobb_mddb.workflow.mddb_clusters:MddbClusters.main",
            "mddb_dihedral_energies = biobb_mddb.workflow.mddb_dihedral_energies:MddbDihedralEnergies.main",
            "mddb_distance_per_residue = biobb_mddb.workflow.mddb_distance_per_residue:MddbDistancePerResidue.main",
            "mddb_energies = biobb_mddb.workflow.mddb_energies:MddbEnergies.main",
            "mddb_helical_parameters = biobb_mddb.workflow.mddb_helical_parameters:MddbHelicalParameters.main",
            "mddb_hydrogen_bonds = biobb_mddb.workflow.mddb_hydrogen_bonds:MddbHydrogenBonds.main",
            "mddb_input_processing = biobb_mddb.workflow.mddb_input_processing:MddbInputProcessing.main",
            "mddb_lipid_interactions = biobb_mddb.workflow.mddb_lipid_interactions:MddbLipidInteractions.main",
            "mddb_lipid_order = biobb_mddb.workflow.mddb_lipid_order:MddbLipidOrder.main",
            "mddb_markov = biobb_mddb.workflow.mddb_markov:MddbMarkov.main",
            "mddb_membrane_channels = biobb_mddb.workflow.mddb_membrane_channels:MddbMembraneChannels.main",
            "mddb_membrane_density = biobb_mddb.workflow.mddb_membrane_density:MddbMembraneDensity.main",
            "mddb_membrane_thickness = biobb_mddb.workflow.mddb_membrane_thickness:MddbMembraneThickness.main",
            "mddb_pca = biobb_mddb.workflow.mddb_pca:MddbPca.main",
            "mddb_pockets = biobb_mddb.workflow.mddb_pockets:MddbPockets.main",
            "mddb_rgyr = biobb_mddb.workflow.mddb_rgyr:MddbRgyr.main",
            "mddb_rmsd_pairwise = biobb_mddb.workflow.mddb_rmsd_pairwise:MddbRmsdPairwise.main",
            "mddb_rmsd_per_residue = biobb_mddb.workflow.mddb_rmsd_per_residue:MddbRmsdPerResidue.main",
            "mddb_rmsds = biobb_mddb.workflow.mddb_rmsds:MddbRmsds.main",
            "mddb_rmsf = biobb_mddb.workflow.mddb_rmsf:MddbRmsf.main",
            "mddb_sasa = biobb_mddb.workflow.mddb_sasa:MddbSasa.main",
            "mddb_tmscores = biobb_mddb.workflow.mddb_tmscores:MddbTmscores.main"
        ]
    },
    classifiers=(
        "Development Status :: 5 - Production/Stable",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: POSIX",
        "Operating System :: Unix"
    ),
)
