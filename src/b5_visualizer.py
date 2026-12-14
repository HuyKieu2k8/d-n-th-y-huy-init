"""
Module: visualizer.py
Nhiệm vụ: Trực quan hóa dữ liệu bằng Matplotlib, tự động xuất các biểu đồ chuẩn báo cáo khoa học (DPI 300)
và trực tiếp hiển thị giao diện Matplotlib để xem, duyệt và in/lưu biểu đồ.
"""

import os
import sys
from typing import Optional, List, Dict, Any

# Đảm bảo mã hóa UTF-8 trên Windows console
if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.widgets import Button
import pandas as pd
import numpy as np


FIGURE_CATALOG: List[Dict[str, str]] = [
    {
        "filename": "01_category_performance.png",
        "title": "Biểu đồ 1: Hiệu Quả Kinh Doanh & Biên Lợi Nhuận Theo Danh Mục",
        "desc": "So sánh Doanh thu (cột) và Biên lợi nhuận % (đường) giữa các nhóm hàng"
    },
    {
        "filename": "02_monthly_sales_trend.png",
        "title": "Biểu đồ 2: Xu Hướng Doanh Thu & Tăng Trưởng Liên Tháng (MoM)",
        "desc": "Doanh thu, lợi nhuận tích lũy và tốc độ tăng trưởng qua các chu kỳ kinh doanh"
    }
]


class DataVisualizer:
    """Class phụ trách vẽ, lưu trữ và trực tiếp hiển thị các biểu đồ phân tích chuyên sâu."""

    def __init__(self, output_dir: str = "outputs/figures", show_plots: bool = False):
        self.output_dir = output_dir
        self.show_plots = show_plots
        os.makedirs(self.output_dir, exist_ok=True)
        # Thiết lập style thẩm mỹ chung
        plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
        plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
        plt.rcParams["axes.unicode_minus"] = False

    def _handle_display(self, fig: plt.Figure, show: Optional[bool] = None) -> None:
        """Hỗ trợ quyết định hiển thị hoặc đóng figure."""
        should_show = self.show_plots if show is None else show
        if should_show:
            print(">> Đang mở cửa sổ biểu đồ Matplotlib... (Đóng cửa sổ để tiếp tục)")
            plt.show()
        plt.close(fig)

    def plot_category_performance(self, category_df: pd.DataFrame, show: Optional[bool] = None) -> str:
        """Biểu đồ 1: Doanh thu và Biên lợi nhuận theo Danh mục hàng hóa."""
        fig, ax1 = plt.subplots(figsize=(10, 6))

        x = np.arange(len(category_df))
        bar_width = 0.55

        # Vẽ Bar chart doanh thu
        bars = ax1.bar(x, category_df["Total_Revenue"] / 1000, width=bar_width, color="#2b5c8f", alpha=0.88, label="Doanh thu (Nghìn USD)")
        ax1.set_xlabel("Danh mục sản phẩm (Category)", fontsize=12, fontweight="bold", labelpad=10)
        ax1.set_ylabel("Doanh thu ($k)", fontsize=12, fontweight="bold", color="#2b5c8f")
        ax1.set_xticks(x)
        ax1.set_xticklabels(category_df["Category"], fontsize=11)
        ax1.tick_params(axis="y", labelcolor="#2b5c8f")

        # Thêm nhãn số liệu trên đầu cột
        for bar in bars:
            height = bar.get_height()
            ax1.annotate(f"${height:,.1f}k",
                         xy=(bar.get_x() + bar.get_width() / 2, height),
                         xytext=(0, 4), textcoords="offset points",
                         ha="center", va="bottom", fontsize=10, fontweight="bold")

        # Đường Line chart thể hiện Biên lợi nhuận (%)
        ax2 = ax1.twinx()
        ax2.plot(x, category_df["Profit_Margin_%"], color="#e74c3c", marker="o", linewidth=2.5, markersize=8, label="Biên lợi nhuận (%)")
        ax2.set_ylabel("Biên lợi nhuận (%)", fontsize=12, fontweight="bold", color="#e74c3c")
        ax2.tick_params(axis="y", labelcolor="#e74c3c")
        ax2.grid(False)

        for i, val in enumerate(category_df["Profit_Margin_%"]):
            ax2.annotate(f"{val:.1f}%", (x[i], val), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=10, fontweight="bold", color="#c0392b")

        plt.title("HIỆU QUẢ KINH DOANH VÀ BIÊN LỢI NHUẬN THEO DANH MỤC SẢN PHẨM", fontsize=14, fontweight="bold", pad=15)
        fig.tight_layout()

        output_path = os.path.join(self.output_dir, "01_category_performance.png")
        plt.savefig(output_path, dpi=300)
        print(f"[Visualizer] Đã lưu: {output_path}")

        self._handle_display(fig, show)
        return output_path

    def plot_monthly_trend(self, monthly_df: pd.DataFrame, show: Optional[bool] = None) -> str:
        """Biểu đồ 2: Xu hướng Doanh thu và Tốc độ tăng trưởng qua các tháng."""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True, gridspec_kw={"height_ratios": [2.5, 1.2]})

        # Biểu đồ vùng (Area Chart / Line) Doanh thu
        ax1.plot(monthly_df["Year_Month"], monthly_df["Total_Revenue"] / 1000, marker="o", color="#1f77b4", linewidth=2.5, label="Doanh thu")
        ax1.fill_between(monthly_df["Year_Month"], monthly_df["Total_Revenue"] / 1000, color="#1f77b4", alpha=0.15)
        ax1.plot(monthly_df["Year_Month"], monthly_df["Total_Profit"] / 1000, marker="s", color="#2ca02c", linewidth=2, linestyle="--", label="Lợi nhuận")
        ax1.set_ylabel("Số tiền ($k)", fontsize=11, fontweight="bold")
        ax1.set_title("XU HƯỚNG DOANH THU & LỢI NHUẬN THEO THÁNG (2024 - 2025)", fontsize=14, fontweight="bold", pad=12)
        ax1.legend(loc="upper left", frameon=True)
        ax1.grid(True, linestyle="--", alpha=0.6)

        # Biểu đồ cột thể hiện tốc độ tăng trưởng MoM (%)
        colors = ["#2ecc71" if val >= 0 else "#e74c3c" for val in monthly_df["MoM_Growth_%"]]
        ax2.bar(monthly_df["Year_Month"], monthly_df["MoM_Growth_%"], color=colors, width=0.6)
        ax2.axhline(0, color="black", linewidth=0.8, linestyle="--")
        ax2.set_ylabel("MoM Growth (%)", fontsize=11, fontweight="bold")
        ax2.set_xlabel("Thời gian (Năm-Tháng)", fontsize=11, fontweight="bold")
        ax2.tick_params(axis="x", rotation=45)
        ax2.grid(True, linestyle="--", alpha=0.6)

        fig.tight_layout()
        output_path = os.path.join(self.output_dir, "02_monthly_sales_trend.png")
        plt.savefig(output_path, dpi=300)
        print(f"[Visualizer] Đã lưu: {output_path}")

        self._handle_display(fig, show)
        return output_path

    def show_interactive_viewer(self, start_index: int = 0) -> None:
        """
        Mở trực tiếp cửa sổ Matplotlib tương tác để duyệt, xem và in toàn bộ các biểu đồ của dự án.
        Hỗ trợ điều hướng bằng nút bấm trên giao diện hoặc phím mũi tên [← / →].
        """
        # Lọc danh sách các biểu đồ đã được xuất thực tế trong outputs/figures
        available_items = [
            item for item in FIGURE_CATALOG
            if os.path.exists(os.path.join(self.output_dir, item["filename"]))
        ]

        if not available_items:
            print("[Visualizer] Chưa có biểu đồ nào trong thư mục outputs/figures để hiển thị.")
            return

        idx = [max(0, min(start_index, len(available_items) - 1))]

        fig = plt.figure(figsize=(15, 9), facecolor="#f8f9fa")
        try:
            fig.canvas.manager.set_window_title("Hệ Thống Trực Quan Hóa Dữ Liệu Bán Lẻ (Matplotlib / Seaborn Viewer)")
        except Exception:
            pass

        # Vùng hiển thị ảnh chính
        ax_img = fig.add_axes([0.04, 0.12, 0.92, 0.80])
        ax_img.axis("off")

        # Vùng chứa các nút điều hướng
        ax_prev = fig.add_axes([0.18, 0.03, 0.16, 0.05])
        ax_dash = fig.add_axes([0.42, 0.03, 0.16, 0.05])
        ax_next = fig.add_axes([0.66, 0.03, 0.16, 0.05])

        btn_prev = Button(ax_prev, "◀ Biểu đồ trước", color="#e0e0e0", hovercolor="#b0bec5")
        btn_dash = Button(ax_dash, "📊 Về Dashboard", color="#bbdefb", hovercolor="#90caf9")
        btn_next = Button(ax_next, "Biểu đồ tiếp ▶", color="#e0e0e0", hovercolor="#b0bec5")

        def render_current_chart():
            item = available_items[idx[0]]
            filepath = os.path.join(self.output_dir, item["filename"])
            img = mpimg.imread(filepath)
            
            ax_img.clear()
            ax_img.imshow(img)
            ax_img.axis("off")
            
            title_text = f"[{idx[0] + 1}/{len(available_items)}] {item['title']}\n{item['desc']}"
            fig.suptitle(title_text, fontsize=13, fontweight="bold", y=0.97, color="#1a237e")
            
            # Chú thích hướng dẫn phía dưới
            fig.text(
                0.5, 0.005,
                "💡 Dùng phím [← / →] để chuyển biểu đồ | Phím [D]: Dashboard | Dùng icon Đĩa mềm (💾) trên thanh công cụ để Lưu / In ảnh",
                ha="center", fontsize=9, color="#555555", style="italic"
            )
            fig.canvas.draw_idle()

        def go_next(event=None):
            idx[0] = (idx[0] + 1) % len(available_items)
            render_current_chart()

        def go_prev(event=None):
            idx[0] = (idx[0] - 1) % len(available_items)
            render_current_chart()

        def go_dashboard(event=None):
            idx[0] = 0
            render_current_chart()

        def on_key(event):
            if event.key in ["right", "down", " "]:
                go_next()
            elif event.key in ["left", "up"]:
                go_prev()
            elif event.key in ["d", "D", "home"]:
                go_dashboard()

        btn_prev.on_clicked(go_prev)
        btn_dash.on_clicked(go_dashboard)
        btn_next.on_clicked(go_next)
        fig.canvas.mpl_connect("key_press_event", on_key)

        # Giữ tham chiếu nút bấm tránh bị garbage-collected
        fig._buttons = [btn_prev, btn_dash, btn_next]

        print("\n" + "=" * 70)
        print("  ĐANG MỞ TRÌNH XEM BIỂU ĐỒ TRỰC TIẾP (MATPLOTLIB)")
        print("=" * 70)
        print(">> Sử dụng các nút bấm [◀ Trước] / [Tiếp ▶] trên giao diện hoặc phím [← / →].")
        print(">> Bấm icon Đĩa mềm (💾) trên thanh công cụ Matplotlib để Lưu / In biểu đồ.")
        print(">> Đóng cửa sổ biểu đồ để quay lại dòng lệnh.")
        print("=" * 70 + "\n")

        render_current_chart()
        plt.show()
        plt.close(fig)

    def show_all_windows(self) -> None:
        """Mở tất cả các biểu đồ hiện có đồng thời trên các cửa sổ riêng biệt."""
        available_items = [
            item for item in FIGURE_CATALOG
            if os.path.exists(os.path.join(self.output_dir, item["filename"]))
        ]
        if not available_items:
            print("[Visualizer] Chưa có biểu đồ nào trong thư mục outputs/figures.")
            return

        print(f">> Đang mở đồng thời {len(available_items)} cửa sổ biểu đồ Matplotlib...")
        for item in available_items:
            filepath = os.path.join(self.output_dir, item["filename"])
            img = mpimg.imread(filepath)
            fig, ax = plt.subplots(figsize=(12, 7))
            try:
                fig.canvas.manager.set_window_title(item["title"])
            except Exception:
                pass
            ax.imshow(img)
            ax.axis("off")
            plt.title(item["title"], fontsize=12, fontweight="bold")
            plt.tight_layout()

        plt.show()
