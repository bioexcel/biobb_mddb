from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_membrane_thickness import mddb_membrane_thickness


class TestMddbMembraneThickness():
    def setup_class(self):
        fx.test_setup(self, 'mddb_membrane_thickness')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_membrane_thickness(self):
        returncode = mddb_membrane_thickness(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.equal(self.paths['output_analysis_filepath'], self.paths['ref_output_analysis_filepath'])
        assert fx.exe_success(returncode)
