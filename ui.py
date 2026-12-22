import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from utils import outcomes, loans, statuses, columns, csv_bytes

blue, teal, ice = "#91ABED", "#9FD7F9", "#CFEBFC"


def plot(fig, height=235):
    fig.update_layout(height=height, margin=dict(l=52 if fig.layout.showlegend else 38, r=12, b=82 if fig.layout.showlegend else 48, t=12) if fig.data[0].type=="bar" else dict(l=0,r=0,b=0,t=8),
                      font=dict(color="#264464", size=12), showlegend=bool(fig.layout.showlegend),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, theme=None, config={"displayModeBar": False, "scrollZoom": False})


def inputs():
    # Tên cột dữ liệu giữ theo UCI, nhãn hiển thị bằng tiếng Việt.
    left, right = st.columns(2)
    balance = left.number_input("Số dư bình quân năm (€)", value=1500, step=100)
    previous = right.number_input("Số lần liên hệ trước", min_value=0, value=1)
    outcome = st.selectbox("Kết quả chiến dịch trước", outcomes.keys(), format_func=outcomes.get)
    left, right = st.columns(2)
    housing = left.radio("Vay mua nhà", loans.keys(), format_func=loans.get, horizontal=True)
    loan = right.radio("Vay cá nhân", loans.keys(), format_func=loans.get, horizontal=True)
    return dict(zip(columns[1:6], [balance, previous, outcome, housing, loan]))


def table(frame, compact=False):
    data = frame.copy()
    for field, mapping in [("poutcome", outcomes), ("contact_status", statuses),
                           ("housing", loans), ("loan", loans)]:
        data[field] = data[field].map(mapping)
    data["score"] = data.score * 100
    order = ["record_id", "score", "balance", "poutcome", "contact_status"]
    if "rank" in data:
        order.insert(0, "rank")
    if not compact:
        order.extend(["previous", "housing", "loan"])
    st.dataframe(data[order], hide_index=True, width="stretch", height=min(490, 39 + 35 * len(data)),
                 column_config={"rank": "Hạng", "record_id": "Mã KH", "balance": "Số dư (€)",
                                "previous": "Lần liên hệ trước", "housing": "Vay mua nhà",
                                "loan": "Vay cá nhân", "poutcome": "Chiến dịch trước",
                                "contact_status": "Trạng thái",
                                "score": st.column_config.ProgressColumn("Điểm tiềm năng", format="%.2f%%",
                                                                         min_value=0, max_value=100, width="medium")})


def download(frame, label, filename):
    st.download_button(label, csv_bytes(frame), filename, "text/csv", icon=":material/download:")


def page_header(title, subtitle):
    from html import escape
    origin = escape(st.session_state.origin)
    st.html(f'<div class="page-head"><div><h1>{escape(title)}</h1>'
            f'<p>{escape(subtitle)}</p></div><span>{origin}</span></div>')
