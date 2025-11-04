import streamlit as st
import pandas as pd

st.set_page_config(page_title="CC • Comparación de Costos", layout="wide")
st.title("4️⃣ CC • Comparación de Costos")

st.header("4️⃣ Comparación de Costos (CC)")
df=st.data_editor(pd.DataFrame({'Alternativa':['A','B'],'Costo':[1000.0,1200.0]}),num_rows='dynamic',key='cc')
if not df.empty:
    base=df['Costo'].iloc[0]
    df['Δ vs Base']=df['Costo']-base
    st.dataframe(df,hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Descargar CSV", csv, file_name="CC.csv", mime="text/csv")
