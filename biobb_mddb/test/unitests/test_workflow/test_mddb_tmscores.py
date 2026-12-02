from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_tmscores import mddb_tmscores


class TestMddbTmscores():
    def setup_class(self):
        fx.test_setup(self, 'mddb_tmscores')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_tmscores(self):
        returncode = mddb_tmscores(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.exe_success(returncode)
