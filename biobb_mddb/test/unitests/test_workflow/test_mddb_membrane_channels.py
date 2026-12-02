from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_membrane_channels import mddb_membrane_channels


class TestMddbMembraneChannels():
    def setup_class(self):
        fx.test_setup(self, 'mddb_membrane_channels')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_membrane_channels(self):
        returncode = mddb_membrane_channels(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.exe_success(returncode)
