import streamlit as st
import math

def executar_script():
    """
    Script de Calculadora Simples
    
    Este script demonstra:
    - Operações matemáticas básicas
    - Validação de entrada numérica
    - Tratamento de erros
    - Interface com múltiplas opções
    """
    
    st.header("🧮 Script: Calculadora Simples")
    
    st.markdown("""
    **Objetivo:** Realizar operações matemáticas básicas e avançadas.
    
    **Funcionalidades:**
    - Operações básicas: +, -, ×, ÷
    - Operações avançadas: potência, raiz quadrada, logaritmo
    - Validação de entradas
    - Histórico de cálculos
    """)
    
    # Abas para diferentes tipos de operações
    tab1, tab2 = st.tabs(["🔢 Operações Básicas", "🔬 Operações Avançadas"])
    
    with tab1:
        operacoes_basicas()
    
    with tab2:
        operacoes_avancadas()
    
    # Histórico de cálculos
    if 'historico_calc' not in st.session_state:
        st.session_state.historico_calc = []
    
    if st.session_state.historico_calc:
        with st.expander("📜 Histórico de Cálculos"):
            for i, calculo in enumerate(reversed(st.session_state.historico_calc[-10:])):
                st.write(f"{i+1}. {calculo}")

def operacoes_basicas():
    """Interface para operações matemáticas básicas"""
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        num1 = st.number_input("Primeiro número:", value=0.0, key="calc_num1")
    
    with col2:
        operacao = st.selectbox(
            "Operação:",
            ["+", "-", "×", "÷"],
            key="calc_operacao"
        )
    
    with col3:
        num2 = st.number_input("Segundo número:", value=0.0, key="calc_num2")
    
    if st.button("Calcular", type="primary", key="btn_calc_basica"):
        try:
            resultado = realizar_operacao_basica(num1, operacao, num2)
            
            # Exibir resultado
            st.success(f"**Resultado:** {num1} {operacao} {num2} = {resultado}")
            
            # Adicionar ao histórico
            calculo = f"{num1} {operacao} {num2} = {resultado}"
            st.session_state.historico_calc.append(calculo)
            
            # Informações adicionais
            with st.expander("📊 Detalhes do Cálculo"):
                st.write(f"**Operação:** {operacao}")
                st.write(f"**Números:** {num1} e {num2}")
                st.write(f"**Resultado:** {resultado}")
                st.write(f"**Tipo do resultado:** {type(resultado).__name__}")
                
        except Exception as e:
            st.error(f"❌ Erro no cálculo: {str(e)}")

def operacoes_avancadas():
    """Interface para operações matemáticas avançadas"""
    
    operacao_avancada = st.selectbox(
        "Escolha a operação:",
        ["Potência (x^y)", "Raiz Quadrada", "Logaritmo Natural", "Logaritmo Base 10"],
        key="calc_op_avancada"
    )
    
    if operacao_avancada == "Potência (x^y)":
        col1, col2 = st.columns(2)
        with col1:
            base = st.number_input("Base:", value=2.0, key="calc_base")
        with col2:
            expoente = st.number_input("Expoente:", value=3.0, key="calc_exp")
        
        if st.button("Calcular Potência", key="btn_potencia"):
            resultado = base ** expoente
            st.success(f"**Resultado:** {base}^{expoente} = {resultado}")
            st.session_state.historico_calc.append(f"{base}^{expoente} = {resultado}")
    
    elif operacao_avancada == "Raiz Quadrada":
        numero = st.number_input("Número:", value=16.0, min_value=0.0, key="calc_raiz")
        
        if st.button("Calcular Raiz", key="btn_raiz"):
            resultado = math.sqrt(numero)
            st.success(f"**Resultado:** √{numero} = {resultado}")
            st.session_state.historico_calc.append(f"√{numero} = {resultado}")
    
    elif operacao_avancada == "Logaritmo Natural":
        numero = st.number_input("Número:", value=2.718, min_value=0.001, key="calc_ln")
        
        if st.button("Calcular Log Natural", key="btn_ln"):
            resultado = math.log(numero)
            st.success(f"**Resultado:** ln({numero}) = {resultado}")
            st.session_state.historico_calc.append(f"ln({numero}) = {resultado}")
    
    else:  # Logaritmo Base 10
        numero = st.number_input("Número:", value=100.0, min_value=0.001, key="calc_log10")
        
        if st.button("Calcular Log Base 10", key="btn_log10"):
            resultado = math.log10(numero)
            st.success(f"**Resultado:** log₁₀({numero}) = {resultado}")
            st.session_state.historico_calc.append(f"log₁₀({numero}) = {resultado}")

def realizar_operacao_basica(num1, operacao, num2):
    """Realiza operações matemáticas básicas"""
    
    if operacao == "+":
        return num1 + num2
    elif operacao == "-":
        return num1 - num2
    elif operacao == "×":
        return num1 * num2
    elif operacao == "÷":
        if num2 == 0:
            raise ValueError("Divisão por zero não é permitida")
        return num1 / num2
    else:
        raise ValueError(f"Operação '{operacao}' não reconhecida")
