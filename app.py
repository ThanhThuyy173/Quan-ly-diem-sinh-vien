import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Hiển thị tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên từ file Colab
data = {
    "Họ và tên": [
        "An",
        "Bình",
        "Chi",
        "Dũng",
        "Hà",
        "Lan",
        "Minh",
        "Nam",
        "Phúc",
        "Trang",
    ],
    "Chuyên cần": [9.0, 8.0, 6.0, 9.5, 7.0, 5.0, 8.5, 6.5, 7.5, 10.0],
    "Giữa kỳ": [8.0, 7.0, 5.5, 9.0, 7.5, 4.5, 8.0, 6.0, 7.0, 9.0],
    "Cuối kỳ": [8.5, 7.5, 4.0, 8.5, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5],
}

df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)


# Xếp loại sinh viên
def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  elif diem >= 7.0:
    return "Khá"
  elif diem >= 5.0:
    return "Trung bình"
  else:
    return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 2. Hiển thị bảng điểm 10 sinh viên
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(
    df.style.format({
        "Chuyên cần": "{:.1f}",
        "Giữa kỳ": "{:.1f}",
        "Cuối kỳ": "{:.1f}",
        "Tổng kết": "{:.2f}",
    }),
    hide_index=True,
    use_container_width=True,
)

# 3. Hiển thị thống kê
st.subheader("2. Thống kê kết quả")
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} sinh viên")

col3, col4 = st.columns(2)
col3.metric(
    "Sinh viên điểm cao nhất",
    f"{sv_cao_nhat['Họ và tên']} ({sv_cao_nhat['Tổng kết']:.2f})",
)
col4.metric(
    "Sinh viên điểm thấp nhất",
    f"{sv_thap_nhat['Họ và tên']} ({sv_thap_nhat['Tổng kết']:.2f})",
)

# 4. Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("3. Tra cứu điểm theo sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv_info = df[df["Họ và tên"] == ten_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sv_info['Chuyên cần']:.1f}")
c2.metric("Giữa kỳ", f"{sv_info['Giữa kỳ']:.1f}")
c3.metric("Cuối kỳ", f"{sv_info['Cuối kỳ']:.1f}")
c4.metric("Tổng kết", f"{sv_info['Tổng kết']:.2f}")
c5.metric("Xếp loại", sv_info["Xếp loại"])

# 5. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_title(
    "BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN", fontsize=13, fontweight="bold"
)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()  # Để tên đầu tiên (An) nằm trên cùng
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)

# 6. Hiển thị họ tên và MSSV ở cuối trang với kích thước chữ nhỏ
st.markdown("---")
st.caption("Người thực hiện: Lê Thị Thanh Thủy  - MSSV: 082308002216")
