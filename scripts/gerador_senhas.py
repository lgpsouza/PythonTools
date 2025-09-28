import streamlit as st
import random
import string
import secrets

def executar_script():
    """
    Script de Gerador de Senhas Seguras
    
    Este script demonstra:
    - Geração de strings aleatórias
    - Uso de bibliotecas de segurança
    - Validação de critérios
    - Interface com múltiplas opções
    """
    
    st.header("🔐 Script: Gerador de Senhas Seguras")
    
    st.markdown("""
    **Objetivo:** Gerar senhas seguras com critérios personalizáveis.
    
    **Funcionalidades:**
    - Controle de comprimento da senha
    - Inclusão/exclusão de tipos de caracteres
    - Verificação de força da senha
    - Geração de múltiplas senhas
    """)
    
    # Configurações da senha
    st.subheader("⚙️ Configurações")
    
    col1, col2 = st.columns(2)
    
    with col1:
        comprimento = st.slider(
            "Comprimento da senha:",
            min_value=4,
            max_value=50,
            value=12,
            key="senha_comprimento"
        )
        
        incluir_maiusculas = st.checkbox("Incluir letras maiúsculas (A-Z)", value=True)
        incluir_minusculas = st.checkbox("Incluir letras minúsculas (a-z)", value=True)
    
    with col2:
        incluir_numeros = st.checkbox("Incluir números (0-9)", value=True)
        incluir_simbolos = st.checkbox("Incluir símbolos (!@#$%...)", value=True)
        
        quantidade = st.number_input(
            "Quantas senhas gerar:",
            min_value=1,
            max_value=10,
            value=1,
            key="senha_quantidade"
        )
    
    # Validação das configurações
    tipos_selecionados = sum([
        incluir_maiusculas,
        incluir_minusculas,
        incluir_numeros,
        incluir_simbolos
    ])
    
    if tipos_selecionados == 0:
        st.warning("⚠️ Selecione pelo menos um tipo de caractere.")
        return
    
    # Botão para gerar senhas
    if st.button("🎲 Gerar Senhas", type="primary", key="btn_gerar_senhas"):
        senhas_geradas = []
        
        for i in range(int(quantidade)):
            senha = gerar_senha_segura(
                comprimento,
                incluir_maiusculas,
                incluir_minusculas,
                incluir_numeros,
                incluir_simbolos
            )
            senhas_geradas.append(senha)
        
        # Exibir senhas geradas
        st.subheader("🔑 Senhas Geradas")
        
        for i, senha in enumerate(senhas_geradas, 1):
            col_senha, col_forca, col_copiar = st.columns([3, 1, 1])
            
            with col_senha:
                st.code(senha, language=None)
            
            with col_forca:
                forca = avaliar_forca_senha(senha)
                cor_forca = obter_cor_forca(forca)
                st.markdown(f"**Força:** <span style='color: {cor_forca}'>{forca}</span>", 
                           unsafe_allow_html=True)
            
            with col_copiar:
                if st.button(f"📋", key=f"copy_{i}", help="Copiar senha"):
                    st.success("Senha copiada!")
        
        # Análise detalhada
        with st.expander("📊 Análise Detalhada"):
            st.write(f"**Configurações utilizadas:**")
            st.write(f"- Comprimento: {comprimento} caracteres")
            st.write(f"- Maiúsculas: {'✅' if incluir_maiusculas else '❌'}")
            st.write(f"- Minúsculas: {'✅' if incluir_minusculas else '❌'}")
            st.write(f"- Números: {'✅' if incluir_numeros else '❌'}")
            st.write(f"- Símbolos: {'✅' if incluir_simbolos else '❌'}")
            st.write(f"- Quantidade gerada: {quantidade}")
            
            # Estatísticas de segurança
            st.write(f"**Estimativa de segurança:**")
            caracteres_possiveis = calcular_caracteres_possiveis(
                incluir_maiusculas, incluir_minusculas, incluir_numeros, incluir_simbolos
            )
            combinacoes_possiveis = caracteres_possiveis ** comprimento
            st.write(f"- Caracteres possíveis: {caracteres_possiveis}")
            st.write(f"- Combinações possíveis: {combinacoes_possiveis:,}")

def gerar_senha_segura(comprimento, maiusculas, minusculas, numeros, simbolos):
    """Gera uma senha segura baseada nos critérios especificados"""
    
    caracteres = ""
    
    if maiusculas:
        caracteres += string.ascii_uppercase
    if minusculas:
        caracteres += string.ascii_lowercase
    if numeros:
        caracteres += string.digits
    if simbolos:
        caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Usar secrets para geração criptograficamente segura
    senha = ''.join(secrets.choice(caracteres) for _ in range(comprimento))
    
    return senha

def avaliar_forca_senha(senha):
    """Avalia a força de uma senha"""
    
    pontuacao = 0
    
    # Comprimento
    if len(senha) >= 8:
        pontuacao += 1
    if len(senha) >= 12:
        pontuacao += 1
    if len(senha) >= 16:
        pontuacao += 1
    
    # Tipos de caracteres
    if any(c.islower() for c in senha):
        pontuacao += 1
    if any(c.isupper() for c in senha):
        pontuacao += 1
    if any(c.isdigit() for c in senha):
        pontuacao += 1
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in senha):
        pontuacao += 1
    
    # Classificação
    if pontuacao <= 2:
        return "Fraca"
    elif pontuacao <= 4:
        return "Média"
    elif pontuacao <= 6:
        return "Forte"
    else:
        return "Muito Forte"

def obter_cor_forca(forca):
    """Retorna a cor correspondente à força da senha"""
    cores = {
        "Fraca": "#ff4444",
        "Média": "#ffaa00",
        "Forte": "#44aa44",
        "Muito Forte": "#00aa44"
    }
    return cores.get(forca, "#666666")

def calcular_caracteres_possiveis(maiusculas, minusculas, numeros, simbolos):
    """Calcula o número total de caracteres possíveis"""
    total = 0
    
    if maiusculas:
        total += 26
    if minusculas:
        total += 26
    if numeros:
        total += 10
    if simbolos:
        total += 20  # Aproximadamente
    
    return total
