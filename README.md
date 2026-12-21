# Streamlit 最小演示应用

一个用于学习 Streamlit 与部署流程的最小 Web 应用，展示常用组件：文本输入、滑块、按钮、数据表格、折线图、多选框。

## 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`。

## 部署到 Streamlit Community Cloud

1. 将本仓库推送到 GitHub；
2. 打开 [share.streamlit.io](https://share.streamlit.io) 并登录（用 GitHub 账号）；
3. 点击「New app」→ 选择本仓库 → 主文件填 `app.py` → 点「Deploy」；
4. 部署完成后即可获得形如 `https://<你的用户名>-<仓库名>.streamlit.app` 的访问域名。
