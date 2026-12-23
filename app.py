import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# QUAN LY DIEM SINH VIEN
# ==============================

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# #1. Tạo DataFrame
# Lưu ý: Đây là dữ liệu mẫu, hãy thay bằng dữ liệu của bạn nếu cần.
data = {
    "Ho_va_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# #2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# #3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_va_ten": "Họ và tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

# #4. Thống kê
st.subheader("Thống kê kết quả học tập")
diem_trung_binh = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())

cot1, cot2, cot3, cot4 = st.columns(4)
cot1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
cot2.metric("Điểm cao nhất", f'{sv_cao_nhat["Tong_ket"]:.2f}',
            help=f'Sinh viên: {sv_cao_nhat["Ho_va_ten"]}')
cot3.metric("Điểm thấp nhất", f'{sv_thap_nhat["Tong_ket"]:.2f}',
            help=f'Sinh viên: {sv_thap_nhat["Ho_va_ten"]}')
cot4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/10")

st.write(
    f'**Sinh viên điểm cao nhất:** {sv_cao_nhat["Ho_va_ten"]} '
    f'({sv_cao_nhat["Tong_ket"]:.2f} điểm)'
)
st.write(
    f'**Sinh viên điểm thấp nhất:** {sv_thap_nhat["Ho_va_ten"]} '
    f'({sv_thap_nhat["Tong_ket"]:.2f} điểm)'
)

# #5. Chọn sinh viên để xem điểm
st.subheader("Tra cứu điểm sinh viên")
ten_sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"].tolist()
)
sinh_vien = df.loc[df["Ho_va_ten"] == ten_sinh_vien].iloc[0]

a, b, c, d, e = st.columns(5)
a.metric("Chuyên cần", f'{sinh_vien["Chuyen_can"]:.1f}')
b.metric("Giữa kỳ", f'{sinh_vien["Giua_ky"]:.1f}')
c.metric("Cuối kỳ", f'{sinh_vien["Cuoi_ky"]:.1f}')
d.metric("Tổng kết", f'{sinh_vien["Tong_ket"]:.2f}')
e.metric("Xếp loại", sinh_vien["Xep_loai"])

# #6. Biểu đồ điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_va_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.3)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Thông tin người tạo ứng dụng
st.markdown("---")
st.caption("Người thực hiện: [Lê Thị Kiều Vy] - MSSV: [082308010853]")
