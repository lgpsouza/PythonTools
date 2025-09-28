import streamlit as st

def executar_script():
    """
    Script de Contador de Caracteres
    
    Este script demonstra:
    - Análise básica de texto
    - Contagem em tempo real
    - Interface simples e eficaz
    - Feedback visual imediato
    """
    
    st.header("🔢 Script: Contador de Caracteres")
    
    st.markdown("""
    **Objetivo:** Contar caracteres, palavras e linhas em tempo real.
    
    **Funcionalidades:**
    - Contagem de caracteres (com e sem espaços)
    - Contagem de palavras
    - Contagem de linhas
    - Análise instantânea
    """)
    
    # Área de texto principal
    texto = st.text_area(
        "Digite ou cole seu texto aqui:",
        placeholder="Comece a digitar e veja a contagem em tempo real...",
        height=200,
        key="texto_contador"
    )
    
    # Análise em tempo real
    if texto:
        # Cálculos
        total_caracteres = len(texto)
        caracteres_sem_espacos = len(texto.replace(' ', '').replace('\n', '').replace('\t', ''))
        total_palavras = len(texto.split()) if texto.strip() else 0
        total_linhas = len(texto.split('\n'))
        total_paragrafos = len([p for p in texto.split('\n\n') if p.strip()])
        
        # Exibir métricas em colunas
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📝 Caracteres", total_caracteres)
        
        with col2:
            st.metric("🔤 Sem Espaços", caracteres_sem_espacos)
        
        with col3:
            st.metric("📖 Palavras", total_palavras)
        
        with col4:
            st.metric("📄 Linhas", total_linhas)
        
        # Informações adicionais
        st.divider()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Estatísticas Detalhadas")
            st.write(f"**Parágrafos:** {total_paragrafos}")
            st.write(f"**Espaços:** {total_caracteres - caracteres_sem_espacos}")
            
            if total_palavras > 0:
                media_chars_palavra = caracteres_sem_espacos / total_palavras
                st.write(f"**Média chars/palavra:** {media_chars_palavra:.1f}")
            
            if total_linhas > 0:
                media_palavras_linha = total_palavras / total_linhas
                st.write(f"**Média palavras/linha:** {media_palavras_linha:.1f}")
        
        with col2:
            st.subheader("⏱️ Estimativas de Tempo")
            
            # Estimativas baseadas em velocidades médias
            tempo_leitura = total_palavras / 200  # 200 palavras por minuto
            tempo_digitacao = total_caracteres / 40  # 40 caracteres por minuto
            
            if tempo_leitura < 1:
                st.write(f"**Tempo de leitura:** {tempo_leitura * 60:.0f} segundos")
            else:
                st.write(f"**Tempo de leitura:** {tempo_leitura:.1f} minutos")
            
            if tempo_digitacao < 1:
                st.write(f"**Tempo de digitação:** {tempo_digitacao * 60:.0f} segundos")
            else:
                st.write(f"**Tempo de digitação:** {tempo_digitacao:.1f} minutos")
        
        # Análise de caracteres especiais
        with st.expander("🔍 Análise Detalhada"):
            analise = analisar_caracteres(texto)
            
            st.write("**Distribuição de Caracteres:**")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write(f"Letras: {analise['letras']} ({analise['letras']/total_caracteres*100:.1f}%)")
                st.write(f"Números: {analise['numeros']} ({analise['numeros']/total_caracteres*100:.1f}%)")
            
            with col2:
                st.write(f"Espaços: {analise['espacos']} ({analise['espacos']/total_caracteres*100:.1f}%)")
                st.write(f"Pontuação: {analise['pontuacao']} ({analise['pontuacao']/total_caracteres*100:.1f}%)")
            
            with col3:
                st.write(f"Maiúsculas: {analise['maiusculas']}")
                st.write(f"Minúsculas: {analise['minusculas']}")
            
            # Caracteres mais frequentes
            if analise['mais_frequentes']:
                st.write("**Caracteres Mais Frequentes:**")
                for char, freq in analise['mais_frequentes'][:5]:
                    char_display = char if char != ' ' else '(espaço)'
                    st.write(f"'{char_display}': {freq} vezes")
    
    else:
        # Estado inicial
        st.info("👆 Digite algo na área de texto acima para ver a análise em tempo real!")
        
        # Exemplo de uso
        st.subheader("💡 Exemplo de Uso")
        
        if st.button("📝 Carregar Texto de Exemplo"):
            exemplo = """Este é um exemplo de texto para demonstrar o contador de caracteres.
            
Você pode ver como a ferramenta analisa:
- Número total de caracteres
- Caracteres sem espaços
- Contagem de palavras
- Número de linhas

É uma ferramenta útil para escritores, estudantes e profissionais que precisam controlar o tamanho de seus textos!"""
            
            st.session_state.texto_contador = exemplo
            st.rerun()

def analisar_caracteres(texto):
    """Analisa a distribuição de caracteres no texto"""
    
    from collections import Counter
    
    letras = sum(1 for c in texto if c.isalpha())
    numeros = sum(1 for c in texto if c.isdigit())
    espacos = sum(1 for c in texto if c.isspace())
    pontuacao = sum(1 for c in texto if not c.isalnum() and not c.isspace())
    maiusculas = sum(1 for c in texto if c.isupper())
    minusculas = sum(1 for c in texto if c.islower())
    
    # Caracteres mais frequentes
    contador = Counter(texto.lower())
    mais_frequentes = contador.most_common(10)
    
    return {
        'letras': letras,
        'numeros': numeros,
        'espacos': espacos,
        'pontuacao': pontuacao,
        'maiusculas': maiusculas,
        'minusculas': minusculas,
        'mais_frequentes': mais_frequentes
    }
