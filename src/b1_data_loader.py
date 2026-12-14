"""
Module: data_loader.py
Nhiệm vụ: Đọc dữ liệu từ file csv, kiểm tra tính toàn vẹn và xuất dữ liệu ra file.
"""

import os
import sys
import pandas as pd
from typing import Optional, Dict, Any

if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


class DataLoader:
    """Class phụ trách nạp và lưu trữ dữ liệu thô / dữ liệu xử lý."""

    def __init__(self, raw_path: str = "data/raw/ecommerce_sales_data.csv"):
        self.raw_path = raw_path

    def load_raw_data(self, path: Optional[str] = None) -> pd.DataFrame:
        """Đọc dữ liệu thô từ file CSV."""
        target_path = path or self.raw_path
        if not os.path.exists(target_path):
            raise FileNotFoundError(f"Không tìm thấy file dữ liệu tại: {target_path}")
        
        print(f"[DataLoader] Đang nạp dữ liệu từ: {target_path} ...")
        df = pd.read_csv(target_path, encoding="utf-8")
        print(f"[DataLoader] Nạp thành công! Kích thước dataset: {df.shape[0]} dòng, {df.shape[1]} cột.")
        return df

    def get_data_overview(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Tạo bản tóm tắt tổng quan về dữ liệu thô."""
        null_counts = df.isnull().sum()
        duplicates_count = int(df.duplicated().sum())
        
        overview = {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "columns": list(df.columns),
            "dtypes": df.dtypes.to_dict(),
            "missing_values": null_counts[null_counts > 0].to_dict(),
            "duplicates_count": duplicates_count,
            "memory_usage_mb": round(df.memory_usage(deep=True).sum() / (1024 * 1024), 2)
        }
        return overview

    def save_processed_data(self, df: pd.DataFrame, output_path: str = "data/processed/cleaned_ecommerce_data.csv") -> None:
        """Lưu DataFrame đã làm sạch ra định dạng CSV."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False, encoding="utf-8")
        print(f"[DataLoader] Dữ liệu đã được lưu thành công vào: {output_path}")
