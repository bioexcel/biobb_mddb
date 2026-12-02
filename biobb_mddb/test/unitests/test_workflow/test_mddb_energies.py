from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_energies import mddb_energies


class TestMddbEnergies():
    def setup_class(self):
        fx.test_setup(self, 'mddb_energies')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_energies(self):
        returncode = mddb_energies(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
