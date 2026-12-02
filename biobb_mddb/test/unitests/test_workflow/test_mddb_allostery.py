import pytest
from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_allostery import mddb_allostery


@pytest.mark.skip(reason='Stand by: Compass is not fully integrated in the MDDB workflow yet')
class TestMddbAllostery():
    def setup_class(self):
        fx.test_setup(self, 'mddb_allostery')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_allostery(self):
        returncode = mddb_allostery(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.exe_success(returncode)
