import streamlit as st
import pandas as pd 
from datetime import datetime

# Configuración de la página
st.set_page_config(page_title="Mi Colonia Digital", page_icon="🏘️")

# Título
st.title("🏘️ Sistema Comunitario de la Colonia")

# --- SECCIÓN 1: AVISOS IMPORTANTES ---
st.info("📢 Aviso: El próximo corte de agua será el viernes a las 10:00 AM.")

# --- SECCIÓN 2: REGISTRO DE REPORTES ---
st.subheader("📝 Crear un Reporte Vecinal")

# Inicializar base de datos en sesión
if "db_reportes" not in st.session_state:
    st.session_state.db_reportes = []

# Formulario
with st.form("form_reporte"):
    nombre = st.text_input("Nombre o Número de Casa")
    categoria = st.selectbox(
        "Asunto",
        ["Seguridad", "Mantenimiento", "Mascotas", "Quejas/Sugerencias"]
    )
    detalle = st.text_area("Explica la situación")
    enviar = st.form_submit_button("Enviar")

# Guardar datos
if enviar:
    if nombre.strip() != "" and detalle.strip() != "":
        nuevo = {
            "Fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Vecino": nombre,
            "Tipo": categoria,
            "Descripción": detalle
        }
        st.session_state.db_reportes.insert(0, nuevo)
        st.success("✅ Reporte enviado correctamente")
    else:
        st.error("⚠️ Completa todos los campos")

# --- SECCIÓN 3: TABLÓN ---
st.divider()
st.subheader("📋 Reportes Recientes")

if len(st.session_state.db_reportes) > 0:
    df = pd.DataFrame(st.session_state.db_reportes)
    st.dataframe(df)
else:
    st.write("No hay reportes todavía")

# --- SECCIÓN 4: CONTACTOS ---
st.sidebar.header("📞 Contactos")
st.sidebar.write("🚒 Bomberos: 911")
st.sidebar.write("👮 Policía: 110")
st.sidebar.write("💧 Agua: 1234")