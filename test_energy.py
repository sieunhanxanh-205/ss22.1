import unittest
from smart_energy_monitor import calculate_energy_financials


class TestSmartEnergyMonitor(unittest.TestCase):

    def test_calculate_under_discount_threshold(self):
        sample_devices = [
            {'id': 'T01', 'old_index': 1000, 'new_index': 5000},  
            {'id': 'T02', 'old_index': 2000, 'new_index': 8000}   
        ]
        total_con, discount, final_cost = calculate_energy_financials(sample_devices)
        
        self.assertEqual(total_con, 10000)
        self.assertEqual(discount, 0)
        self.assertEqual(final_cost, 30000000.0)

    def test_calculate_exactly_at_discount_threshold(self):
        sample_devices = [
            {'id': 'T01', 'old_index': 0, 'new_index': 50000} 
        ]
        total_con, discount, final_cost = calculate_energy_financials(sample_devices)
        
        self.assertEqual(total_con, 50000)
        self.assertEqual(discount, 3)
        self.assertEqual(final_cost, 145500000.0)

    def test_calculate_empty_device_list(self):
        sample_devices = []
        total_con, discount, final_cost = calculate_energy_financials(sample_devices)
        
        self.assertEqual(total_con, 0)
        self.assertEqual(discount, 0)
        self.assertEqual(final_cost, 0.0)


if __name__ == "__main__":
    unittest.main()