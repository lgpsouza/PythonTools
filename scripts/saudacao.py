import streamlit as st

def executar_script():
    """
    Script de Saudação Personalizada
    
    Este script demonstra:
    - Entrada de dados do usuário
    - Processamento simples de strings
    - Validação de entrada
    - Exibição de resultados formatados
    """
    
    st.header("🎯 Script: Saudação Personalizada")
    
    st.markdown("""
    **Objetivo:** Criar uma saudação personalizada baseada no nome do usuário.
    
    **O que este script faz:**
    - Recebe o nome do usuário
    - Processa e formata a saudação
    - Exibe informações adicionais sobre o processamento
    """)
    
    # Campo de entrada para o nome
    nome_usuario = st.text_input(
        "Digite seu nome:",
        placeholder="Ex: Maria Silva",
        help="Digite seu nome completo para receber uma saudação personalizada",
        key="saudacao_nome"
    )
    
    # Opções adicionais
    col1, col2 = st.columns(2)
    
    with col1:
        incluir_emoji = st.checkbox("Incluir emoji na saudação", value=True)
    
    with col2:
        tipo_saudacao = st.selectbox(
            "Tipo de saudação:",
            ["Formal", "Casual", "Entusiasmada"],
            index=1
        )
    
    # Botão para processar
    if st.button("Gerar Saudação", type="primary", key="btn_saudacao"):
        if nome_usuario.strip():
            # Lógica do script
            saudacao_base = processar_saudacao(nome_usuario, tipo_saudacao, incluir_emoji)
            
            # Exibir resultado
            st.success(saudacao_base)
            
            # Informações técnicas
            with st.expander("📊 Detalhes do Processamento"):
                st.write(f"**Nome recebido:** {nome_usuario}")
                st.write(f"**Número de caracteres:** {len(nome_usuario)}")
                st.write(f"**Número de palavras:** {len(nome_usuario.split())}")
                st.write(f"**Tipo de saudação:** {tipo_saudacao}")
                st.write(f"**Emoji incluído:** {'Sim' if incluir_emoji else 'Não'}")
                
                # Código do processamento
                st.code(f"""
# Código executado:
nome = "{nome_usuario}"
tipo = "{tipo_saudacao}"
emoji = {incluir_emoji}

saudacao = processar_saudacao(nome, tipo, emoji)
                """, language="python")
        else:
            st.warning("⚠️ Por favor, digite seu nome antes de gerar a saudação.")

def processar_saudacao(nome, tipo_saudacao, incluir_emoji):
    """
    Função que processa a saudação baseada nos parâmetros
    """
    emoji = "🚀" if incluir_emoji else ""
    
    if tipo_saudacao == "Formal":
        return f"Prezado(a) {nome}, seja bem-vindo(a) ao meu portfólio de projetos Python. {emoji}"
    elif tipo_saudacao == "Casual":
        return f"Oi, {nome}! Bem-vindo(a) ao meu portfólio de projetos Python. {emoji}"
    else:  # Entusiasmada
        return f"Olá, {nome}! Que incrível ter você aqui no meu portfólio de projetos Python! {emoji}"
