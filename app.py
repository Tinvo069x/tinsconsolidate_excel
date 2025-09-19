import os
import pandas as pd
import streamlit as st

# 📂 Thư mục chứa file Excel (trên cloud không đọc được ổ C:, nên dùng upload)
st.title("Excel Consolidator")

uploaded_files = st.file_uploader("Upload multiple Excel files", type=["xlsx", "xls"], accept_multiple_files=True)

if uploaded_files:
    dfs = []
    for file in uploaded_files:
        df = pd.read_excel(file, header=0)
        df["SourceFile"] = file.name
        dfs.append(df)

    if dfs:
        final_df = pd.concat(dfs, ignore_index=True)
        st.write("### Consolidated Data", final_df)

        # Nút download
        @st.cache_data
        def convert_df(df):
            return df.to_excel(index=False, engine="xlsxwriter")

        excel_bytes = convert_df(final_df)
        st.download_button("Download Consolidated Excel",
                           excel_bytes,
                           "Consolidated.xlsx",
                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
