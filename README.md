# DỰ ÁN PHÂN TÍCH DỮ LIỆU BÁN LẺ & PHÂN KHÚC KHÁCH HÀNG (E-COMMERCE EDA & RFM ANALYSIS)

Dự án phân tích dữ liệu toàn diện (End-to-End Data Analysis) xây dựng hoàn toàn bằng ngôn ngữ lập trình **Python**, ứng dụng chuyên sâu bộ ba thư viện nền tảng: **NumPy**, **Pandas** và **Matplotlib**.

---

## 📌 MỤC TIÊU DỰ ÁN

1. **Tiền xử lý & Chuẩn hóa dữ liệu thô**: Tự động phát hiện và xử lý trùng lặp, imputation dữ liệu khuyết thiếu, chuẩn hóa thời gian và phát hiện giá trị dị biệt (outliers) bằng phương pháp **IQR của NumPy**.
2. **Khám phá dữ liệu (EDA - Exploratory Data Analysis)**: Đo lường các chỉ số xu hướng tập trung (Mean, Median), phân tán (Std, Variance, Quantiles) và hình dạng phân phối (Skewness, Kurtosis).
3. **Phân tích hiệu quả kinh doanh đa chiều**: Đánh giá doanh số, biên lợi nhuận theo danh mục sản phẩm, kênh thanh toán và địa bàn kinh doanh.
4. **Phân khúc khách hàng mục tiêu bằng mô hình RFM**: Ứng dụng kỹ thuật phân vị (Quantile scoring) trên 3 chiều **Recency - Frequency - Monetary** để chia khách hàng thành các phân khúc (Champions, Loyal, At Risk, Hibernating,...).
5. **Trực quan hóa trực quan, khoa học**: Tự động xuất 2 biểu đồ phân tích chất lượng cao (300 DPI) bằng Matplotlib phục vụ báo cáo và thuyết trình.

---

## 📁 CẤU TRÚC THƯ MỤC DỰ ÁN

```text
D:\dự án code huy init\
│
├── data/
│   ├── raw/
│   │   └── ecommerce_sales_data.csv        # Tập dữ liệu thô ban đầu (3,510 bản ghi)
│   └── processed/
│       └── cleaned_ecommerce_data.csv      # Tập dữ liệu đã làm sạch & tạo đặc trưng
│
├── src/
│   ├── __init__.py                         # Khởi tạo package
│   ├── data_loader.py                      # Module nạp, kiểm tra toàn vẹn và lưu trữ dữ liệu
│   ├── data_cleaner.py                     # Module làm sạch, điền khuyết thiếu & lọc IQR outliers
│   ├── statistical_analysis.py             # Module tính toán thống kê mô tả, MoM growth & tương quan
│   ├── customer_segmentation.py            # Module phân khúc khách hàng theo mô hình RFM
│   └── visualizer.py                       # Module vẽ & xuất biểu đồ Matplotlib (DPI 300)
│
├── outputs/
│   ├── figures/                            # Chứa các biểu đồ phân tích trực quan xuất tự động
│   │   ├── 01_category_performance.png
│   │   └── 02_monthly_sales_trend.png
│   └── reports/                            # Chứa báo cáo phân tích dữ liệu hoàn chỉnh
│       ├── Bao_Cao_Phan_Tich_Du_Lieu.docx
│       └── Bao_Cao_Phan_Tich_Du_Lieu.pdf
│
├── report_materials/
│   └── TU_DANH_GIA_DU_AN.md                # Bản tự chấm điểm theo 5 tiêu chí của biểu mẫu
│
├── main.py                                 # File điều phối chạy toàn bộ chương trình (CLI & Menu)
├── requirements.txt                        # Danh sách thư viện phụ thuộc
├── README.md                               # Hướng dẫn chi tiết dự án
└── .gitignore                              # Cấu hình bỏ qua file tạm cho Git
```

---

## 🚀 HƯỚNG DẪN CÀI ĐẶT & CHẠY CHƯƠNG TRÌNH

### 1. Cài đặt các thư viện cần thiết

Mở terminal / PowerShell tại thư mục dự án và chạy:

```bash
pip install -r requirements.txt
```

### 2. Chạy toàn bộ quy trình tự động & Mở trực tiếp biểu đồ (End-to-End Pipeline)

```bash
python main.py
```

*Chương trình sẽ tự động nạp dữ liệu, làm sạch, tính toán thống kê, phân khúc RFM, xuất các báo cáo và **ngay khi có kết quả cuối cùng sẽ trực tiếp mở cửa sổ Matplotlib tương tác** để trình chiếu, duyệt và in/lưu toàn bộ các biểu đồ.*

- **Phím mũi tên `←` / `→`**: Chuyển đổi giữa các biểu đồ.
- **Phím `D`**: Trở về Bảng điều khiển tổng hợp (Executive Dashboard).
- **Icon Đĩa mềm (💾) trên thanh công cụ Matplotlib**: Lưu / In biểu đồ độ phân giải cao 300 DPI (PNG, PDF, SVG).
- *(Tùy chọn) Chạy không mở giao diện (chỉ lưu file)*: `python main.py --no-show`

---

## 📊 KẾT QUẢ VÀ CÁC BIỂU ĐỒ CHÍNH

1. **Hiệu quả kinh doanh theo Danh mục (`01_category_performance.png`)**: Thể hiện doanh thu vượt trội của nhóm Hàng Điện tử (Electronics) chiếm hơn 74% doanh thu, đồng thời so sánh biên lợi nhuận giữa các nhóm ngành.
2. **Xu hướng kinh doanh theo tháng (`02_monthly_sales_trend.png`)**: Biểu đồ kép phản ánh doanh thu qua các chu kỳ năm và tốc độ tăng trưởng liên tháng (MoM Growth Rate).

---
