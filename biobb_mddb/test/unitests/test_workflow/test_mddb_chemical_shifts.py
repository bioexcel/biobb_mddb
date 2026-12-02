import pytest
from biobb_common.tools import test_fixtures as fx
from biobb_mddb.workflow.mddb_chemical_shifts import mddb_chemical_shifts


@pytest.mark.skip(reason='Stand by: LEGOLAS is not fully integrated in the MDDB workflow yet')
class TestMddbChemicalShifts():
    def setup_class(self):
        fx.test_setup(self, 'mddb_chemical_shifts')

    def teardown_class(self):
        fx.test_teardown(self)

    def test_mddb_chemical_shifts(self):
        returncode = mddb_chemical_shifts(properties=self.properties, **self.paths)
        assert fx.not_empty(self.paths['output_analysis_filepath'])
        assert fx.equal(self.paths['output_analysis_filepath'], self.paths['ref_output_analysis_filepath'])
        assert fx.exe_success(returncode)
