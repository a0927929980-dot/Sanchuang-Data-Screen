import streamlit as st
import pandas as pd
import numpy as np

# === 1. 设置网页标题和布局 ===
st.set_page_config(page_title="三创赛大数据分析平台", layout="wide")

# === 2. 模拟一些电商数据 (假装是从京东爬下来的) ===
data = pd.DataFrame({
    '日期': pd.date_range(start='2025-01-01', periods=30),
    '全网销量': np.random.randint(100, 500, 30),
    '好评率': np.random.uniform(0.8, 0.99, 30)
})

# === 3. 侧边栏 (控制台) ===
st.sidebar.header("🔍 数据筛选控制器")
selected_category = st.sidebar.selectbox("选择分析品类", ["蓝牙耳机", "智能手表", "平板电脑"])
st.sidebar.info(f"当前分析对象：{selected_category}")

# === 4. 主页面内容 ===
st.title(f"🏆 {selected_category} - 市场舆情与销量监测大屏")
st.markdown("---") # 分割线

# 第一排：核心指标卡片 (KPI)
col1, col2, col3 = st.columns(3)
col1.metric("今日实时销量", "4,230 单", "+12%")
col2.metric("全网总评论数", "12,456 条", "+8%")
col3.metric("AI情感分析-好评度", "94.5%", "-1.2%")

# 第二排：图表展示区
c1, c2 = st.columns((2, 1)) # 左边宽，右边窄

with c1:
    st.subheader("📈 近30天销量趋势分析")
    st.line_chart(data.set_index('日期')['全网销量'])

with c2:
    st.subheader("☁️ 用户评论热词 (模拟)")
    word_data = pd.DataFrame({'词语': ['音质好', '续航久', '降噪', '发货快', '有点贵'], '出现次数': [500, 450, 300, 200, 100]})
    st.bar_chart(word_data.set_index('词语'))

# === 5. 底部数据表 ===
with st.expander("查看详细原始数据"):
    st.dataframe(data)