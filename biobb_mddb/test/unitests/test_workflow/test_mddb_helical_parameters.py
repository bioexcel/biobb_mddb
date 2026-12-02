from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_helical_parameters import mddb_helical_parameters


class TestMddbHelicalParameters():
    def setup_class(self):
        fx.test_setup(self, 'mddb_helical_parameters')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_helical_parameters(self):
        returncode = mddb_helical_parameters(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
