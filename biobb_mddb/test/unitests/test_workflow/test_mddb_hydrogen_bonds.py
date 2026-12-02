from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_hydrogen_bonds import mddb_hydrogen_bonds


class TestMddbHydrogenBonds():
    def setup_class(self):
        fx.test_setup(self, 'mddb_hydrogen_bonds')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_hydrogen_bonds(self):
        returncode = mddb_hydrogen_bonds(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
