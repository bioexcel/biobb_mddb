from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_dihedral_energies import mddb_dihedral_energies


class TestMddbDihedralEnergies():
    def setup_class(self):
        fx.test_setup(self, 'mddb_dihedral_energies')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_dihedral_energies(self):
        returncode = mddb_dihedral_energies(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.exe_success(returncode)
