import unittest
import os
from system_monitor.monitor import SystemMonitor
from utils.exporter import DataExporter

class TestAutomationSuite(unittest.TestCase):
    
    def setUp(self):
        """This runs before every test."""
        self.monitor = SystemMonitor()

    def test_system_monitor_metrics(self):
        """Tests if the monitor accurately fetches CPU, RAM, and Disk."""
        metrics = self.monitor.get_system_metrics()
        self.assertIn('cpu_percent', metrics)
        self.assertIn('ram_percent', metrics)
        self.assertTrue(0 <= metrics['cpu_percent'] <= 100)
        self.assertTrue(0 <= metrics['ram_percent'] <= 100)

    def test_json_exporter(self):
        """Tests if the exporter can successfully write a file."""
        test_data = {"test_metric": 99.9, "status": "Healthy"}
        test_filename = "test_export.json"
        
        # Run export
        filepath = DataExporter.export_to_json(test_data, test_filename)
        
        # Check if file exists
        self.assertIsNotNone(filepath)
        self.assertTrue(os.path.exists(filepath))
        
        # Clean up test file
        if os.path.exists(filepath):
            os.remove(filepath)

if __name__ == '__main__':
    unittest.main()