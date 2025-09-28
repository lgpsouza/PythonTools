import streamlit as st

def executar_script():
    """
    Script de Conversor de Unidades
    
    Este script demonstra:
    - Conversões entre diferentes unidades
    - Interface com múltiplas categorias
    - Validação de entrada
    - Cálculos precisos
    """
    
    st.header("📏 Script: Conversor de Unidades")
    
    st.markdown("""
    **Objetivo:** Converter valores entre diferentes unidades de medida.
    
    **Categorias disponíveis:**
    - Comprimento (metros, quilômetros, milhas, etc.)
    - Peso (quilogramas, libras, onças, etc.)
    - Temperatura (Celsius, Fahrenheit, Kelvin)
    - Área (metros quadrados, hectares, acres, etc.)
    """)
    
    # Seleção da categoria
    categoria = st.selectbox(
        "Escolha a categoria:",
        ["📏 Comprimento", "⚖️ Peso", "🌡️ Temperatura", "📐 Área"],
        key="categoria_conversao"
    )
    
    if categoria == "📏 Comprimento":
        converter_comprimento()
    elif categoria == "⚖️ Peso":
        converter_peso()
    elif categoria == "🌡️ Temperatura":
        converter_temperatura()
    elif categoria == "📐 Área":
        converter_area()

def converter_comprimento():
    """Interface para conversão de comprimento"""
    
    st.subheader("📏 Conversão de Comprimento")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        valor = st.number_input("Valor:", value=1.0, min_value=0.0, key="comp_valor")
    
    with col2:
        unidade_origem = st.selectbox(
            "De:",
            ["Milímetro", "Centímetro", "Metro", "Quilômetro", "Polegada", "Pé", "Jarda", "Milha"],
            key="comp_origem"
        )
    
    with col3:
        unidade_destino = st.selectbox(
            "Para:",
            ["Milímetro", "Centímetro", "Metro", "Quilômetro", "Polegada", "Pé", "Jarda", "Milha"],
            index=2,
            key="comp_destino"
        )
    
    if st.button("Converter Comprimento", key="btn_comp"):
        resultado = calcular_comprimento(valor, unidade_origem, unidade_destino)
        
        st.success(f"**{valor} {unidade_origem} = {resultado:.6f} {unidade_destino}**")
        
        # Informações adicionais
        with st.expander("📊 Detalhes da Conversão"):
            st.write(f"**Valor original:** {valor} {unidade_origem}")
            st.write(f"**Valor convertido:** {resultado:.6f} {unidade_destino}")
            st.write(f"**Fator de conversão:** {resultado/valor:.6f}")

def converter_peso():
    """Interface para conversão de peso"""
    
    st.subheader("⚖️ Conversão de Peso")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        valor = st.number_input("Valor:", value=1.0, min_value=0.0, key="peso_valor")
    
    with col2:
        unidade_origem = st.selectbox(
            "De:",
            ["Miligrama", "Grama", "Quilograma", "Tonelada", "Onça", "Libra", "Stone"],
            index=2,
            key="peso_origem"
        )
    
    with col3:
        unidade_destino = st.selectbox(
            "Para:",
            ["Miligrama", "Grama", "Quilograma", "Tonelada", "Onça", "Libra", "Stone"],
            index=1,
            key="peso_destino"
        )
    
    if st.button("Converter Peso", key="btn_peso"):
        resultado = calcular_peso(valor, unidade_origem, unidade_destino)
        
        st.success(f"**{valor} {unidade_origem} = {resultado:.6f} {unidade_destino}**")
        
        with st.expander("📊 Detalhes da Conversão"):
            st.write(f"**Valor original:** {valor} {unidade_origem}")
            st.write(f"**Valor convertido:** {resultado:.6f} {unidade_destino}")

def converter_temperatura():
    """Interface para conversão de temperatura"""
    
    st.subheader("🌡️ Conversão de Temperatura")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        valor = st.number_input("Temperatura:", value=0.0, key="temp_valor")
    
    with col2:
        unidade_origem = st.selectbox(
            "De:",
            ["Celsius", "Fahrenheit", "Kelvin"],
            key="temp_origem"
        )
    
    with col3:
        unidade_destino = st.selectbox(
            "Para:",
            ["Celsius", "Fahrenheit", "Kelvin"],
            index=1,
            key="temp_destino"
        )
    
    if st.button("Converter Temperatura", key="btn_temp"):
        resultado = calcular_temperatura(valor, unidade_origem, unidade_destino)
        
        st.success(f"**{valor}° {unidade_origem} = {resultado:.2f}° {unidade_destino}**")
        
        with st.expander("📊 Detalhes da Conversão"):
            st.write(f"**Temperatura original:** {valor}° {unidade_origem}")
            st.write(f"**Temperatura convertida:** {resultado:.2f}° {unidade_destino}")
            
            # Informações sobre as escalas
            if unidade_destino == "Kelvin":
                st.info("Kelvin é a escala absoluta de temperatura (0K = -273.15°C)")
            elif unidade_destino == "Fahrenheit":
                st.info("Fahrenheit: Escala comum nos EUA (32°F = 0°C, 212°F = 100°C)")

def converter_area():
    """Interface para conversão de área"""
    
    st.subheader("📐 Conversão de Área")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        valor = st.number_input("Valor:", value=1.0, min_value=0.0, key="area_valor")
    
    with col2:
        unidade_origem = st.selectbox(
            "De:",
            ["Metro²", "Quilômetro²", "Hectare", "Acre", "Pé²", "Jarda²"],
            key="area_origem"
        )
    
    with col3:
        unidade_destino = st.selectbox(
            "Para:",
            ["Metro²", "Quilômetro²", "Hectare", "Acre", "Pé²", "Jarda²"],
            index=2,
            key="area_destino"
        )
    
    if st.button("Converter Área", key="btn_area"):
        resultado = calcular_area(valor, unidade_origem, unidade_destino)
        
        st.success(f"**{valor} {unidade_origem} = {resultado:.6f} {unidade_destino}**")

# Funções de cálculo
def calcular_comprimento(valor, origem, destino):
    """Converte unidades de comprimento"""
    
    # Fatores de conversão para metros
    fatores_para_metro = {
        "Milímetro": 0.001,
        "Centímetro": 0.01,
        "Metro": 1.0,
        "Quilômetro": 1000.0,
        "Polegada": 0.0254,
        "Pé": 0.3048,
        "Jarda": 0.9144,
        "Milha": 1609.344
    }
    
    # Converter para metros, depois para unidade destino
    metros = valor * fatores_para_metro[origem]
    resultado = metros / fatores_para_metro[destino]
    
    return resultado

def calcular_peso(valor, origem, destino):
    """Converte unidades de peso"""
    
    # Fatores de conversão para gramas
    fatores_para_grama = {
        "Miligrama": 0.001,
        "Grama": 1.0,
        "Quilograma": 1000.0,
        "Tonelada": 1000000.0,
        "Onça": 28.3495,
        "Libra": 453.592,
        "Stone": 6350.29
    }
    
    # Converter para gramas, depois para unidade destino
    gramas = valor * fatores_para_grama[origem]
    resultado = gramas / fatores_para_grama[destino]
    
    return resultado

def calcular_temperatura(valor, origem, destino):
    """Converte unidades de temperatura"""
    
    # Converter para Celsius primeiro
    if origem == "Fahrenheit":
        celsius = (valor - 32) * 5/9
    elif origem == "Kelvin":
        celsius = valor - 273.15
    else:
        celsius = valor
    
    # Converter de Celsius para destino
    if destino == "Fahrenheit":
        return celsius * 9/5 + 32
    elif destino == "Kelvin":
        return celsius + 273.15
    else:
        return celsius

def calcular_area(valor, origem, destino):
    """Converte unidades de área"""
    
    # Fatores de conversão para metros quadrados
    fatores_para_m2 = {
        "Metro²": 1.0,
        "Quilômetro²": 1000000.0,
        "Hectare": 10000.0,
        "Acre": 4046.86,
        "Pé²": 0.092903,
        "Jarda²": 0.836127
    }
    
    # Converter para m², depois para unidade destino
    m2 = valor * fatores_para_m2[origem]
    resultado = m2 / fatores_para_m2[destino]
    
    return resultado
