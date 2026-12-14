"""
Module: statistical_analysis.py
Nhiệm vụ: Tính toán các chỉ số thống kê mô tả, ma trận tương quan, tốc độ tăng trưởng và phân tích kinh doanh đa chiều.
"""

import numpy as np
import pandas as pd
from typing import Dict, Any


class StatisticalAnalyzer:
    """Class phụ trách phân tích số liệu thống kê sử dụng NumPy và Pandas."""

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def compute_descriptive_stats(self, columns: list = None) -> pd.DataFrame:
        """
        Tính toán các chỉ số thống kê mô tả chuyên sâu bằng NumPy & Pandas:
        Trung bình (Mean), Trung vị (Median), Độ lệch chuẩn (Std),
        Phương sai (Variance), Độ lệch (Skewness), Độ nhọn (Kurtosis), Percentiles (25%, 50%, 75%, 95%).
        """
        if columns is None:
            columns = ["Total_Sales", "Profit", "Quantity", "Unit_Price", "Discount", "Customer_Rating", "Age"]

        valid_cols = [col for col in columns if col in self.df.columns]
        stats_data = []

        for col in valid_cols:
            vals = self.df[col].dropna().values
            mean_val = np.mean(vals)
            median_val = np.median(vals)
            std_val = np.std(vals, ddof=1)
            var_val = np.var(vals, ddof=1)
            min_val = np.min(vals)
            max_val = np.max(vals)
            p25, p50, p75, p95 = np.percentile(vals, [25, 50, 75, 95])
            
            # Tính Skewness và Kurtosis bằng Pandas Series
            series = pd.Series(vals)
            skew_val = series.skew()
            kurt_val = series.kurtosis()

            stats_data.append({
                "Chỉ số": col,
                "Mean": round(mean_val, 2),
                "Median": round(median_val, 2),
                "Std": round(std_val, 2),
                "Variance": round(var_val, 2),
                "Min": round(min_val, 2),
                "Max": round(max_val, 2),
                "P25": round(p25, 2),
                "P75": round(p75, 2),
                "P95": round(p95, 2),
                "Skewness": round(skew_val, 3),
                "Kurtosis": round(kurt_val, 3)
            })

        result_df = pd.DataFrame(stats_data)
        return result_df

    def analyze_category_performance(self) -> pd.DataFrame:
        """Phân tích hiệu quả kinh doanh theo từng danh mục hàng hóa (Category)."""
        grouped = self.df.groupby("Category").agg(
            Total_Orders=("Transaction_ID", "count"),
            Total_Revenue=("Total_Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Order_Value=("Total_Sales", "mean"),
            Avg_Rating=("Customer_Rating", "mean")
        ).reset_index()

        # Tính tỷ lệ đóng góp doanh thu (%) và biên lợi nhuận trung bình (%)
        total_rev = grouped["Total_Revenue"].sum()
        grouped["Revenue_Contribution_%"] = np.round((grouped["Total_Revenue"] / total_rev) * 100, 2)
        grouped["Profit_Margin_%"] = np.round((grouped["Total_Profit"] / grouped["Total_Revenue"]) * 100, 2)
        
        # Sắp xếp giảm dần theo doanh thu
        return grouped.sort_values(by="Total_Revenue", ascending=False).reset_index(drop=True)

    def analyze_city_performance(self) -> pd.DataFrame:
        """Phân tích doanh thu và quy mô đơn hàng theo tỉnh / thành phố."""
        city_stats = self.df.groupby("City").agg(
            Total_Orders=("Transaction_ID", "count"),
            Total_Revenue=("Total_Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Customer_Age=("Age", "mean")
        ).reset_index()

        city_stats["Avg_Revenue_Per_Order"] = np.round(city_stats["Total_Revenue"] / city_stats["Total_Orders"], 2)
        return city_stats.sort_values(by="Total_Revenue", ascending=False).reset_index(drop=True)

    def analyze_monthly_trend(self) -> pd.DataFrame:
        """Phân tích xu hướng doanh thu qua từng tháng và tính tốc độ tăng trưởng (MoM Growth Rate)."""
        monthly = self.df.groupby("Year_Month").agg(
            Total_Revenue=("Total_Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Order_Count=("Transaction_ID", "count")
        ).reset_index()

        monthly = monthly.sort_values("Year_Month").reset_index(drop=True)
        
        # Tính tốc độ tăng trưởng doanh thu liên tháng (MoM Growth %)
        revenue_vals = monthly["Total_Revenue"].values
        growth_rates = np.zeros(len(revenue_vals))
        growth_rates[1:] = np.round(((revenue_vals[1:] - revenue_vals[:-1]) / revenue_vals[:-1]) * 100, 2)
        monthly["MoM_Growth_%"] = growth_rates

        return monthly

    def compute_correlation_matrix(self) -> pd.DataFrame:
        """Tính toán ma trận tương quan Pearson giữa các thuộc tính số lượng."""
        num_cols = ["Total_Sales", "Profit", "Quantity", "Unit_Price", "Discount", "Customer_Rating", "Age"]
        valid_cols = [c for c in num_cols if c in self.df.columns]
        corr_matrix = self.df[valid_cols].corr(method="pearson").round(3)
        return corr_matrix
