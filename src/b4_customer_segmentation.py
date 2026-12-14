"""
Module: customer_segmentation.py
Nhiệm vụ: Phân khúc khách hàng bằng mô hình RFM (Recency, Frequency, Monetary) kết hợp NumPy và Pandas.
"""

import numpy as np
import pandas as pd
from datetime import datetime


class CustomerSegmentation:
    """Class thực hiện phân tích RFM để phân nhóm khách hàng mục tiêu."""

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def compute_rfm_metrics(self) -> pd.DataFrame:
        """
        Tính toán 3 chỉ số cốt lõi RFM cho từng khách hàng:
        - Recency (R): Số ngày tính từ đơn hàng gần nhất tới ngày mốc tham chiếu.
        - Frequency (F): Tổng số đơn hàng đã thực hiện.
        - Monetary (M): Tổng giá trị chi tiêu của khách hàng.
        """
        # Mốc thời gian tham chiếu là ngày sau ngày mua hàng cuối cùng trong dữ liệu
        reference_date = self.df["Order_Date"].max() + pd.Timedelta(days=1)

        rfm = self.df.groupby("Customer_ID").agg(
            Recency=("Order_Date", lambda x: (reference_date - x.max()).days),
            Frequency=("Transaction_ID", "count"),
            Monetary=("Total_Sales", "sum"),
            Avg_Rating=("Customer_Rating", "mean")
        ).reset_index()

        # Tính điểm R, F, M từ 1 đến 4 (Quantile scoring)
        # Recency càng nhỏ thì điểm càng cao (mua gần đây)
        rfm["R_Score"] = pd.qcut(rfm["Recency"], q=4, labels=[4, 3, 2, 1]).astype(int)
        
        # Frequency và Monetary càng lớn thì điểm càng cao
        # Do tần suất có thể có trùng giá trị, sử dụng rank(method='first')
        rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), q=4, labels=[1, 2, 3, 4]).astype(int)
        rfm["M_Score"] = pd.qcut(rfm["Monetary"], q=4, labels=[1, 2, 3, 4]).astype(int)

        # Tính điểm tổng hợp RFM
        rfm["RFM_Score"] = (
            rfm["R_Score"].astype(str) + 
            rfm["F_Score"].astype(str) + 
            rfm["M_Score"].astype(str)
        )

        # Phân loại nhóm khách hàng dựa trên logic điểm số
        def segment_customer(row):
            r = row["R_Score"]
            f = row["F_Score"]
            m = row["M_Score"]
            
            if r >= 3 and f >= 3 and m >= 3:
                return "Champions (Khách hàng VIP)"
            elif r >= 3 and f >= 2:
                return "Loyal Customers (Khách hàng Trung thành)"
            elif r >= 3 and f == 1:
                return "New Customers (Khách hàng Mới)"
            elif r == 2 and f >= 2:
                return "Potential Loyalists (Khách tiềm năng)"
            elif r <= 2 and f >= 3:
                return "At Risk (Nguy cơ rời bỏ)"
            else:
                return "Hibernating (Ngủ đông / Rời bỏ)"

        rfm["Customer_Segment"] = rfm.apply(segment_customer, axis=1)
        return rfm

    def get_segment_summary(self, rfm_df: pd.DataFrame) -> pd.DataFrame:
        """Thống kê chi tiết đặc tính của từng nhóm khách hàng."""
        summary = rfm_df.groupby("Customer_Segment").agg(
            Customer_Count=("Customer_ID", "count"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
            Total_Spending=("Monetary", "sum"),
            Avg_Spending=("Monetary", "mean"),
            Avg_Rating=("Avg_Rating", "mean")
        ).reset_index()

        total_customers = len(rfm_df)
        total_revenue = rfm_df["Monetary"].sum()

        summary["Customer_Ratio_%"] = np.round((summary["Customer_Count"] / total_customers) * 100, 2)
        summary["Revenue_Ratio_%"] = np.round((summary["Total_Spending"] / total_revenue) * 100, 2)
        summary["Avg_Recency"] = np.round(summary["Avg_Recency"], 1)
        summary["Avg_Frequency"] = np.round(summary["Avg_Frequency"], 1)
        summary["Avg_Spending"] = np.round(summary["Avg_Spending"], 2)
        summary["Avg_Rating"] = np.round(summary["Avg_Rating"], 2)

        return summary.sort_values(by="Total_Spending", ascending=False).reset_index(drop=True)
