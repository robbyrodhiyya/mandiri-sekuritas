import yaml
import os

class ConfigLoader:
    def __init__(self, filename='db_config.yaml', config_dir='config'):
        try:
            base_path = os.path.dirname(os.path.dirname(__file__))
        except NameError:
            base_path = os.path.abspath(os.path.join(os.getcwd(), '..'))

        self.full_path = os.path.join(base_path, config_dir, filename)

        if not os.path.exists(self.full_path):
            raise FileNotFoundError(f"Config file not found at: {self.full_path}")

        self._config = self._load()

    def _load(self):
        with open(self.full_path, 'r') as file:
            return yaml.safe_load(file)

    def get(self, key, default=None):
        return self._config.get(key, default)

    def get_all(self):
        return self._config

    def __getitem__(self, key):
        return self._config[key]


config_loader = ConfigLoader()
config_database = config_loader.get('databases')
config_report = config_loader.get('report')