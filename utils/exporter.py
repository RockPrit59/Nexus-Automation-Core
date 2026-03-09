import csv
import json
import os
import logging
import config

class DataExporter:
    @staticmethod
    def export_to_csv(data_dict, filename):
        """Exports a simple dictionary to a CSV file."""
        filepath = os.path.join(config.BASE_DIR, filename)
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Metric', 'Value']) # Headers
                for key, value in data_dict.items():
                    writer.writerow([key, value])
            logging.info(f"Data successfully exported to {filepath}")
            return filepath
        except Exception as e:
            logging.error(f"CSV Export Error: {e}")
            return None

    @staticmethod
    def export_to_json(data_dict, filename):
        """Exports a dictionary to a JSON file."""
        filepath = os.path.join(config.BASE_DIR, filename)
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data_dict, f, indent=4)
            logging.info(f"Data successfully exported to {filepath}")
            return filepath
        except Exception as e:
            logging.error(f"JSON Export Error: {e}")
            return None