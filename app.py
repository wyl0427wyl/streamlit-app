# -*- coding: utf-8 -*-
"""Streamlit 最小演示应用
展示 Streamlit 常用组件：文本输入、滑块、按钮、表格、图表、多选框。
"""
import numpy as np
import pandas as pd
import streamlit as st

# 页面基础配置（标题、图标、布局）
st.set_page_config(page_title="我的 Streamlit 演示", page_icon="🎈", layout="centered")

st.title("🎈 欢迎使用 Streamlit")
st.markdown("这是一个**最小演示应用**，展示 Streamlit 的常用组件。")

# ---- 1. 文本输入 ----
st.header("1️⃣ 文本输入")
name = st.text_input("请输入你的名字", "同学")

# ---- 2. 滑块 ----
st.header("2️⃣ 滑块")
age = st.slider("拖动选择年龄", 0, 100, 20)

# ---- 3. 按钮 ----
st.header("3️⃣ 按钮")
if st.button("点击问好"):
    st.success(f"你好，{name}！你今年 {age} 岁 🎉")
else:
    st.info("点一下按钮试试 👆")

# ---- 4. 数据表格 ----
st.header("4️⃣ 数据表格")
df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "分数": [85, 92, 78, 88],
        "城市": ["北京", "上海", "广州", "深圳"],
    }
)
st.dataframe(df, use_container_width=True)

# ---- 5. 折线图 ----
st.header("5️⃣ 折线图")
st.markdown("下面是用随机数生成的示例折线图：")
chart_data = pd.DataFrame(
    np.random.RandomState(42).randn(30, 3),
    columns=["数据A", "数据B", "数据C"],
)
st.line_chart(chart_data)

# ---- 6. 多选框 ----
st.header("6️⃣ 多选框")
options = st.multiselect(
    "选择你感兴趣的方向", ["Python", "爬虫", "AI", "RAG", "数据可视化"]
)
if options:
    st.write("你选择了：", ", ".join(options))

st.divider()
st.caption("© 2026 课程演示应用 | 由 Streamlit 构建")
