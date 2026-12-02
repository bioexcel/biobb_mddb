from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_distance_per_residue import mddb_distance_per_residue


class TestMddbDistancePerResidue():
    def setup_class(self):
        fx.test_setup(self, 'mddb_distance_per_residue')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_distance_per_residue(self):
        returncode = mddb_distance_per_residue(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
