from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_clusters import mddb_clusters


class TestMddbClusters():
    def setup_class(self):
        fx.test_setup(self, 'mddb_clusters')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_clusters(self):
        returncode = mddb_clusters(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_zip_path'])
        assert fx.exe_success(returncode)
