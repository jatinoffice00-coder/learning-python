import json
from pathlib import Path
from datetime import datetime
from util import catch_errors
import pandas as pd

class Storage:
    def __init__(self):
        root_dir = Path.cwd()
        self.file_path = root_dir / "basic" / "expense.json"
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_path.touch(exist_ok=True)

    @catch_errors
    def add_data(self, expense):
        data = self._read_file()
        expense["ID"] = len(data) + 1
        data.append(expense)

        with self.file_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        return expense

    @catch_errors
    def get_data(self,**filters):
        data = self._convert_data_to_pandas()
        data['Date'] = pd.to_datetime(data['Date'], format='mixed')
        data["Amount"] = data["Amount"].astype(int)
        if not filters:
            return data
        mask = pd.Series(True, index=data.index)
        for col, val in filters.items():
            if val is None or col not in data.columns:
                continue

            is_string_col = pd.api.types.is_string_dtype(data[col])

            if isinstance(val, (list, tuple, set)):
                if len(val) == 0:
                    continue
                if is_string_col:
                    lower_vals = [str(v).lower() for v in val]
                    mask &= data[col].astype(str).str.lower().isin(lower_vals)
                else:
                    mask &= data[col].isin(val)
            else:
                if is_string_col:
                    mask &= data[col].astype(str).str.lower() == str(val).lower()
                else:
                    mask &= data[col] == val
        return data[mask]

    @catch_errors
    def _read_file(self):
        try:
            with self.file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            data = []

        return data

    @catch_errors
    def delete_expense_id(self, id):
        data = self._read_file()
        deleted_data = dict
        for d in data:
            if d.get("ID") == id:
                deleted_data = d
                data.remove(d)
                break

        with self.file_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        return deleted_data
        

    @catch_errors
    def _convert_data_to_pandas(self):
        return pd.read_json(self.file_path)
        