import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from utils import statuses, priority
from ui import page_header, plot, table, blue, teal, ice

data = st.session_state.scored
counts = data.contact_status.value_counts().reindex(list(statuses), fill_value=0)
available = counts["not_contacted"]
page_header("Tiền gửi kỳ hạn", f"{available:,} hồ sơ chờ liên hệ trong tổng số {len(data):,} hồ sơ.")
with st.container(border=True, key="glass_metrics"):
    metrics = st.columns(4)
    metrics[0].metric("Tổng hồ sơ", f"{len(data):,}")
    for col, (key, label) in zip(metrics[1:], statuses.items()):
        col.metric(label, f"{counts[key]:,}")
left, right = st.columns([1.45, 1])
with left.container(border=True, key="glass_distribution"):
    st.subheader("Phân bố điểm tiềm năng")
    st.caption("Số hồ sơ theo khoảng xác suất đăng ký (%)")
    edges = [0, 2, 4, 6, 8, 10, 20, 100]
    bins = pd.cut(data.score * 100, edges, include_lowest=True).value_counts(sort=False)
    bars = go.Figure(go.Bar(x=[f"{i}–{j}" for i, j in zip(edges, edges[1:])], y=bins.tolist(),
                            marker_color=blue, hovertemplate="%{x}% · %{y} hồ sơ<extra></extra>"))
    bars.update_yaxes(gridcolor="#E2EBF1", rangemode="tozero")
    bars.update_xaxes(tickangle=-35)
    plot(bars)
with right.container(border=True, key="glass_status"):
    st.subheader("Trạng thái liên hệ")
    st.caption("Tỷ trọng trong toàn bộ chiến dịch")
    pie = go.Figure(go.Pie(labels=list(statuses.values()), values=counts.tolist(), hole=.73,
                           marker_colors=[blue, teal, ice], sort=False, textinfo="none",
                           hovertemplate="%{label} · %{value} (%{percent})<extra></extra>"))
    pie.add_annotation(text=f"<b>{available/len(data):.0%}</b><br>Chờ gọi", showarrow=False, font_size=16)


    plot(pie, 191)
    legend = "　".join(f'<span style="color:{color}">●</span> {label}'
                       for color, label in zip([blue, teal, ice], statuses.values()))
    st.markdown(f'<div style="text-align:center;font-size:14px">{legend}</div>', unsafe_allow_html=True)
title, link = st.columns([3, 1])
title.subheader("5 hồ sơ ưu tiên tiếp theo")
link.page_link("views/priority.py", label="Xem danh sách →")
if available:
    table(priority(data, 5), compact=True)
else:
    st.info("Đã xử lý tất cả hồ sơ.")
