"""Invariantes e cálculos independentes do estudo; executar com unittest."""
import unittest,math
import modelo_fluxo as m

class CostModelTests(unittest.TestCase):
    def test_retention_mass_balance(self):
        self.assertAlmostEqual(m.ING*60*m.GIB,3.5e15,delta=1)
        self.assertAlmostEqual(m.DAY*30,m.ING)
    def test_graduated_hot(self):
        self.assertAlmostEqual(m.hot(51200),51200*.026)
        self.assertAlmostEqual(m.hot(512001),51200*.026+460800*.025+.0239)
        self.assertEqual(m.hot(0),0)
    def test_cross_account_copy_not_free(self):
        b=m.scenarios()['B — ciclo de vida']
        self.assertAlmostEqual(b['Recuperação Cold para cópia'],3.5e15/60/2**30*.03)
        self.assertEqual(b['Execução da cópia entre contas'],240)
    def test_common_costs_not_counted_twice(self):
        f=m.flow();b_mdf=sum(m.scenarios('synapse')['B — ciclo de vida'].values());b_db=sum(m.scenarios()['B — ciclo de vida'].values())
        self.assertAlmostEqual(f['subtotal_mdf'],b_mdf+sum(f['common'].values())+3934.8)
        self.assertAlmostEqual(f['subtotal_db'],b_db+sum(f['common'].values())+sum(f['db'].values()))
    def test_sql_serving_costs(self):
        self.assertAlmostEqual(m.serving('databricks_sql')["Databricks SQL serverless (Medium, 24 DBU/h)"],3024.)
        self.assertAlmostEqual(m.serving('synapse')["Synapse serverless (700 TB processados)"],3500.)
        self.assertAlmostEqual(3500/(m.DBSQL_DBU_HOUR*m.P['dbsql']),208.33333333333334)
    def test_disk_provision_is_time_based(self):
        self.assertAlmostEqual(m.flow()['db']['Provisão discos (9 P10 + 8 P20)'],(9*19.71+8*73.22)*180/730)
    def test_initial_is_separate(self):
        self.assertEqual(m.initial()['Lotes equivalentes'],1800)
        self.assertAlmostEqual(m.initial()['Cópia'],43200)
    def test_one_retry_adds_one_batch(self):
        a=m.flow();b=m.flow(repeats=1)
        self.assertAlmostEqual(b['mdf']['Mapping Data Flows (80 vCore)']-a['mdf']['Mapping Data Flows (80 vCore)'],80*6*.27325)
        self.assertEqual(a['common']['Armazenamento bruto e intermediário'],b['common']['Armazenamento bruto e intermediário'])
    def test_extra_retention_cost_monotonic(self):
        self.assertGreater(m.flow(raw_days=30)['subtotal_db'],m.flow()['subtotal_db'])
    def test_decimal_units_and_window(self):
        self.assertAlmostEqual(m.flow()['raw_day_tb'],3.888888888888889)
        self.assertAlmostEqual(1.5+6+.5,8)
        self.assertGreater(4.5+17.5+.5,8)

if __name__=='__main__':unittest.main()
