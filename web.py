import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
from PIL import Image
import numpy as np
from collections import namedtuple
from math import radians, acos, asin, cos, sin, tan, atan, degrees, sqrt


# Insert an icon
icon = Image.open("Resources/Volve.jpg")

# State the design of the app
st.set_page_config(page_title="Campo Volve", page_icon=icon)

# Inset CSS Codes to improve the design of the app
st.markdown(
    """
<style>
h1 {text-align: center;
}
body {background-color: #DCE3D5;
      width: 1400px;
      margin: 15px auto;
}
footer {
  display: none;
}
</style>""",
    unsafe_allow_html=True,
)


# Insert title for app
st.title("Historial de prducción campo Volve")

st.write("---")

# Add information of the app
st.markdown("""
El campo Volve, ubicado en el Mar del Norte, fue un proyecto offshore desarrollado
 principalmente por la compañía noruega Equinor (antes Statoil). Entró en producción
  en 2008 y se caracterizó por extraer tanto petróleo como gas natural mediante una
   plataforma flotante tipo jack-up. Su operación combinó perforación direccional
    y sistemas de separación en superficie para optimizar la recuperación de hidrocarburos.

Durante su vida útil, Volve destacó por su eficiencia en la gestión de recursos y por 
implementar tecnologías de monitoreo en tiempo real, lo que permitió maximizar la 
producción y reducir riesgos ambientales. El campo fue cerrado en 2016, y sus datos 
técnicos se liberaron posteriormente como un recurso abierto para investigación y 
desarrollo en la industria energética.
""")

expander = st.expander("Information")
expander.write("Aplicacion para visualizar el historial de producción del campo Volve.")



image = Image.open("Resources/Volve.jpg")
st.image(image, width=1400, use_container_width=True)


# Add title to the sidebar section
st.sidebar.title("⬇ Navigation")


# Add sections of the app
with st.sidebar:
    options = option_menu(menu_title="Menu", options=["Home", "Data", "Plots"],
                          icons=["house", "database-fill", "calculator"])
