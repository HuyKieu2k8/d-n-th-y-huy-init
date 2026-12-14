"""
Module: data_cleaner.py
Nhiệm vụ: Tiền xử lý, làm sạch dữ liệu, xử lý khuyết thiếu, ngoại lệ và kỹ thuật tạo đặc trưng (Feature Engineering).
"""

import sys
import numpy as np
import pandas as pd
from typing import Tuple, Dict, Any

if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


class DataCleaner:
    """Class phụ trách tiền xử lý và chuẩn hóa dữ liệu."""

    def __init__(self, df: pd.DataFrame):
        # Sao chép dataframe để không làm ảnh hưởng bản gốc
        self.df = df.copy()
        self.cleaning_log: Dict[str, Any] = {}

    def remove_duplicates(self) -> "DataCleaner":
        """Xóa các bản ghi trùng lặp hoàn toàn."""
        initial_len = len(self.df)
        self.df.drop_duplicates(inplace=True)
        removed = initial_len - len(self.df)
        self.cleaning_log["duplicates_removed"] = removed
        print(f"[DataCleaner] Đã xóa {removed} dòng trùng lặp.")
        return self

    def handle_missing_values(self) -> "DataCleaner":
        """
        Xử lý giá trị khuyết thiếu (Missing Values):
        - Customer_Rating: Thay bằng trung vị (median) theo danh mục sản phẩm (Category).
        - Discount: Điền giá trị 0.0 (giả định không có chiết khấu).
        """
        initial_missing = self.df.isnull().sum().to_dict()
        
        # Điền Discount khuyết thiếu
        if "Discount" in self.df.columns:
            self.df["Discount"] = self.df["Discount"].fillna(0.0)

        # Điền Customer_Rating bằng median của từng Category
        if "Customer_Rating" in self.df.columns:
            median_ratings = self.df.groupby("Category")["Customer_Rating"].transform("median")
            self.df["Customer_Rating"] = self.df["Customer_Rating"].fillna(median_ratings)
            # Nếu còn sót, điền bằng trung vị tổng thể
            overall_median = self.df["Customer_Rating"].median()
            self.df["Customer_Rating"] = self.df["Customer_Rating"].fillna(overall_median)

        self.cleaning_log["initial_missing"] = {k: v for k, v in initial_missing.items() if v > 0}
        self.cleaning_log["remaining_missing"] = int(self.df.isnull().sum().sum())
        print(f"[DataCleaner] Đã hoàn tất xử lý missing values. Số ô null còn lại: {self.cleaning_log['remaining_missing']}.")
        return self

    def standardize_and_engineer_features(self) -> "DataCleaner":
        """
        Chuẩn hóa kiểu dữ liệu và tạo đặc trưng mới (Feature Engineering):
        - Chuyển Order_Date sang datetime
        - Trích xuất: Year, Month, Year_Month, Day_Of_Week, Quarter
        - Tính Profit_Margin (%) = (Profit / Total_Sales) * 100
        """
        # Chuyển đổi định dạng ngày tháng
        self.df["Order_Date"] = pd.to_datetime(self.df["Order_Date"])
        
        # Trích xuất thời gian
        self.df["Year"] = self.df["Order_Date"].dt.year
        self.df["Month"] = self.df["Order_Date"].dt.month
        self.df["Year_Month"] = self.df["Order_Date"].dt.to_period("M").astype(str)
        self.df["Quarter"] = self.df["Order_Date"].dt.to_period("Q").astype(str)
        self.df["Day_Name"] = self.df["Order_Date"].dt.day_name()

        # Tính tỷ suất lợi nhuận (Profit Margin)
        # Sử dụng numpy where để tránh chia cho 0
        self.df["Profit_Margin"] = np.where(
            self.df["Total_Sales"] > 0,
            np.round((self.df["Profit"] / self.df["Total_Sales"]) * 100, 2),
            0.0
        )

        print("[DataCleaner] Đã chuẩn hóa kiểu dữ liệu và sinh thêm các đặc trưng thời gian & tỷ suất lợi nhuận.")
        return self

    def detect_outliers_iqr(self, column: str = "Total_Sales") -> Tuple[int, float, float]:
        """
        Phát hiện ngoại lệ (Outliers) bằng phương pháp Interquartile Range (IQR) của NumPy.
        Trả về số lượng ngoại lệ, ngưỡng dưới (lower_bound) và ngưỡng trên (upper_bound).
        """
        values = self.df[column].values
        q25, q75 = np.percentile(values, [25, 75])
        iqr = q75 - q25
        lower_bound = q25 - 1.5 * iqr
        upper_bound = q75 + 1.5 * iqr

        outliers_mask = (values < lower_bound) | (values > upper_bound)
        num_outliers = int(np.sum(outliers_mask))
        
        self.cleaning_log[f"outliers_{column}"] = {
            "q25": round(float(q25), 2),
            "q75": round(float(q75), 2),
            "iqr": round(float(iqr), 2),
            "lower_bound": round(float(lower_bound), 2),
            "upper_bound": round(float(upper_bound), 2),
            "count": num_outliers
        }
        print(f"[DataCleaner] Cột '{column}': Phát hiện {num_outliers} ngoại lệ theo quy tắc 1.5*IQR (Ngưỡng: [{lower_bound:.2f}, {upper_bound:.2f}]).")
        return num_outliers, float(lower_bound), float(upper_bound)

    def run_cleaning_pipeline(self) -> Tuple[pd.DataFrame, Dict[str, Any]]:
        """Thực thi toàn bộ chuỗi tiền xử lý dữ liệu."""
        self.remove_duplicates()
        self.handle_missing_values()
        self.standardize_and_engineer_features()
        self.detect_outliers_iqr("Total_Sales")
        self.detect_outliers_iqr("Profit")
        return self.df, self.cleaning_log
