from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_rmsd_pairwise import mddb_rmsd_pairwise


class TestMddbRmsdPairwise():
    def setup_class(self):
        fx.test_setup(self, 'mddb_rmsd_pairwise')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_rmsd_pairwise(self):
        returncode = mddb_rmsd_pairwise(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
