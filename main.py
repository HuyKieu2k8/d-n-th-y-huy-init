"""
Chương trình chính (Main Pipeline) - Phân Tích Dữ Liệu Bán Lẻ & Hành Vi Khách Hàng
Công nghệ: Python, NumPy, Pandas, Matplotlib
Tác giả: Huy
"""

import sys
import os
import argparse

# Đảm bảo mã hóa UTF-8 trên Windows console
if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Đảm bảo đường dẫn import tương đối chuẩn xác
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.b1_data_loader import DataLoader
from src.b2_data_cleaner import DataCleaner
from src.b3_statistical_analysis import StatisticalAnalyzer
from src.b4_customer_segmentation import CustomerSegmentation
from src.b5_visualizer import DataVisualizer


def print_banner():
    banner = """
    ========================================================================
       HỆ THỐNG PHÂN TÍCH DỮ LIỆU BÁN LẺ & PHÂN KHÚC KHÁCH HÀNG (EDA & RFM)
               Thư viện sử dụng: NumPy, Pandas, Matplotlib
    ========================================================================
    """
    print(banner)


def run_full_pipeline(show_plot: bool = True):
    print_banner()

    # Bước 1: Nạp dữ liệu
    print("\n--- BƯỚC 1: NẠP DỮ LIỆU & KIỂM TRA TỔNG QUAN ---")
    loader = DataLoader(raw_path="data/raw/ecommerce_sales_data.csv")
    raw_df = loader.load_raw_data()
    overview = loader.get_data_overview(raw_df)
    print(f">> Tổng số dòng: {overview['total_rows']:,} | Số cột: {overview['total_columns']}")
    print(f">> Số dòng trùng lặp phát hiện: {overview['duplicates_count']}")
    print(f">> Cột có dữ liệu khuyết thiếu: {overview['missing_values']}")

    # Bước 2: Tiền xử lý & Làm sạch dữ liệu
    print("\n--- BƯỚC 2: TIỀN XỬ LÝ & LÀM SẠCH DỮ LIỆU ---")
    cleaner = DataCleaner(raw_df)
    cleaned_df, cleaning_log = cleaner.run_cleaning_pipeline()
    loader.save_processed_data(cleaned_df, "data/processed/cleaned_ecommerce_data.csv")

    # Bước 3: Phân tích Thống kê Mô tả & Kinh doanh
    print("\n--- BƯỚC 3: PHÂN TÍCH THỐNG KÊ MÔ TẢ (NUMPY & PANDAS) ---")
    stats = StatisticalAnalyzer(cleaned_df)
    
    desc_df = stats.compute_descriptive_stats()
    print("\n[Bảng thống kê mô tả 5 số & các tham số tập trung - phân tán]:")
    print(desc_df[["Chỉ số", "Mean", "Median", "Std", "Min", "Max", "Skewness"]].to_string(index=False))

    cat_df = stats.analyze_category_performance()
    print("\n[Hiệu quả kinh doanh theo Danh mục sản phẩm]:")
    print(cat_df[["Category", "Total_Orders", "Total_Revenue", "Total_Profit", "Revenue_Contribution_%", "Profit_Margin_%"]].to_string(index=False))

    city_df = stats.analyze_city_performance()
    print("\n[Hiệu quả theo Thành phố]:")
    print(city_df[["City", "Total_Orders", "Total_Revenue", "Avg_Revenue_Per_Order"]].to_string(index=False))

    monthly_df = stats.analyze_monthly_trend()
    corr_df = stats.compute_correlation_matrix()

    # Bước 4: Phân khúc Khách hàng RFM
    print("\n--- BƯỚC 4: PHÂN KHÚC KHÁCH HÀNG BẰNG MÔ HÌNH RFM ---")
    segmenter = CustomerSegmentation(cleaned_df)
    rfm_df = segmenter.compute_rfm_metrics()
    rfm_summary = segmenter.get_segment_summary(rfm_df)
    print("\n[Bảng tóm tắt các nhóm khách hàng theo RFM]:")
    print(rfm_summary[["Customer_Segment", "Customer_Count", "Customer_Ratio_%", "Total_Spending", "Revenue_Ratio_%", "Avg_Frequency"]].to_string(index=False))

    # Bước 5: Trực quan hóa dữ liệu (Data Visualization)
    print("\n--- BƯỚC 5: TRỰC QUAN HÓA DỮ LIỆU & XUẤT BIỂU ĐỒ (DPI 300) ---")
    visualizer = DataVisualizer(output_dir="outputs/figures", show_plots=False)
    visualizer.plot_category_performance(cat_df)
    visualizer.plot_monthly_trend(monthly_df)

    print("\n>> HOÀN TẤT TOÀN BỘ QUY TRÌNH PHÂN TÍCH THÀNH CÔNG! <<\n")

    # Bước 6: Trực tiếp mở cửa sổ Matplotlib để hiển thị và in biểu đồ
    if show_plot:
        print("--- BƯỚC 6: TRỰC TIẾP HIỂN THỊ BIỂU ĐỒ (MATPLOTLIB) ---")
        print(">> Đang trực tiếp mở giao diện Matplotlib để trình chiếu biểu đồ...")
        print(">> Mẹo: Bấm icon Đĩa mềm (💾) trên thanh công cụ của Matplotlib để Lưu / In ảnh 300 DPI.")
        print(">> Dùng các phím [← / →] hoặc các nút trên giao diện để chuyển giữa các biểu đồ.\n")
        visualizer.show_interactive_viewer()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Data Analysis Pipeline")
    parser.add_argument("--no-show", action="store_true", help="Chạy pipeline mà không mở cửa sổ giao diện Matplotlib (chỉ lưu file)")
    args = parser.parse_args()

    run_full_pipeline(show_plot=not args.no_show)
