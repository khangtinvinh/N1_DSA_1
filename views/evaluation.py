import streamlit as st
import plotly.graph_objects as go
from utils import evaluate
from ui import page_header, plot, blue, teal

page_header("Đánh giá mô hình", "Dữ liệu UCI · 70% huấn luyện, 15% xác thực, 15% kiểm thử")
results = evaluate()
left, right = st.columns(2)
for panel, fields, title, note, unit in [
    (left, ["Logistic", "Thứ tự nguồn"], "Tỷ lệ đăng ký trong Top-K", "6.782 hồ sơ kiểm thử · Precision@K", "%"),
    (right, ["Heap", "Sorting"], "Thời gian chọn Top-K", "6.782 hồ sơ xác thực · Trung bình 10 lần chạy", " ms"),
]:
    with panel.container(border=True, key=f"glass_{fields[0]}"):
        st.subheader(title)
        st.caption(note)
        fig = go.Figure()
        for field, color in zip(fields, [teal, blue]):
            fig.add_bar(x=["Top " + str(k) for k in results.K], y=results[field].tolist(),
                        name=field, marker_color=color, text=[f"{v:.2f}{unit}" for v in results[field]])
        fig.update_yaxes(ticksuffix=unit, gridcolor="#E2EBF1", rangemode="tozero")
        fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-.15))
        plot(fig, 310)
st.dataframe(results.rename(columns={"Logistic":"Logistic (%)","Thứ tự nguồn":"Thứ tự nguồn (%)",
                                    "Heap":"Heap (ms)","Sorting":"Sorting (ms)"}).round(3), hide_index=True)
st.write("Precision@K là tỷ lệ hồ sơ thực sự đăng ký trong K hồ sơ được chọn. Thứ tự nguồn lấy K dòng đầu của tập kiểm thử.")
st.caption("Hai thuật toán được đối chiếu để bảo đảm cùng kết quả. Thời gian phụ thuộc máy chủ. Dữ liệu nhập trong phiên chỉ phục vụ mô phỏng chiến dịch.")
st.markdown("[Bank Marketing · UCI](https://doi.org/10.24432/C5K306) · Moro, Rita & Cortez (2014) · CC BY 4.0")
