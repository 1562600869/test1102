import json
import os
from pathlib import Path


class Storage:
    DEFAULT_PATH = os.path.join(str(Path.home()), '.greenhouse.json')

    def __init__(self, file_path=None):
        self.file_path = file_path or self.DEFAULT_PATH
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            self._save_data({'crops': {}})

    def _load_data(self):
        with open(self.file_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_data(self, data):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_crop(self, crop_name, crop_data):
        data = self._load_data()
        data['crops'][crop_name] = crop_data
        self._save_data(data)

    def get_crop(self, crop_name):
        data = self._load_data()
        return data['crops'].get(crop_name)

    def get_all_crops(self):
        data = self._load_data()
        return data['crops']

    def update_crop(self, crop_name, crop_data):
        data = self._load_data()
        if crop_name in data['crops']:
            data['crops'][crop_name] = crop_data
            self._save_data(data)
            return True
        return False
