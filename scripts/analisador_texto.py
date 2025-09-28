import streamlit as st
import re
from collections import Counter

def executar_script():
    """
    Script de Analisador de Texto
    
    Este script demonstra:
    - Análise estatística de texto
    - Expressões regulares
    - Manipulação de strings avançada
    - Visualização de dados
    """
    
    st.header("📝 Script: Analisador de Texto")
    
    st.markdown("""
    **Objetivo:** Analisar textos e fornecer estatísticas detalhadas sobre seu conteúdo.
    
    **Funcionalidades:**
    - Contagem de palavras, caracteres e parágrafos
    - Análise de frequência de palavras
    - Detecção de padrões com regex
    - Métricas de legibilidade
    """)
    
    # Área de entrada de texto
    st.subheader("📄 Entrada de Texto")
    
    # Opções de entrada
    opcao_entrada = st.radio(
        "Como deseja inserir o texto?",
        ["✍️ Digitar/Colar", "📁 Exemplo Predefinido"],
        key="opcao_entrada_texto"
    )
    
    if opcao_entrada == "✍️ Digitar/Colar":
        texto_input = st.text_area(
            "Digite ou cole seu texto aqui:",
            placeholder="Cole seu texto aqui para análise...",
            height=200,
            key="texto_usuario"
        )
    else:
        exemplos = {
            "Texto Literário": """Era uma vez, em uma terra muito distante, um reino onde a magia e a realidade se entrelaçavam de forma harmoniosa. Os habitantes deste lugar viviam em paz, cultivando não apenas suas terras, mas também seus sonhos e aspirações. Cada dia trazia novas descobertas e aventuras inesperadas.""",
            
            "Texto Técnico": """A implementação de algoritmos de machine learning requer uma compreensão profunda dos dados subjacentes. O processo de análise exploratória de dados é fundamental para identificar padrões, outliers e correlações significativas. Técnicas de pré-processamento, como normalização e tratamento de valores ausentes, são essenciais para garantir a qualidade dos resultados.""",
            
            "Texto Jornalístico": """O mercado de tecnologia apresentou crescimento significativo no último trimestre, impulsionado principalmente pelo aumento da demanda por soluções digitais. Empresas de diversos setores investiram pesadamente em transformação digital, resultando em oportunidades de emprego e inovação tecnológica."""
        }
        
        exemplo_selecionado = st.selectbox(
            "Escolha um exemplo:",
            list(exemplos.keys()),
            key="exemplo_texto"
        )
        
        texto_input = st.text_area(
            "Texto selecionado:",
            value=exemplos[exemplo_selecionado],
            height=200,
            key="texto_exemplo"
        )
    
    if not texto_input.strip():
        st.warning("⚠️ Por favor, insira um texto para análise.")
        return
    
    # Botão para analisar
    if st.button("🔍 Analisar Texto", type="primary", key="btn_analisar"):
        # Realizar análise
        resultados = analisar_texto(texto_input)
        
        # Exibir resultados
        exibir_resultados_analise(texto_input, resultados)

def analisar_texto(texto):
    """Realiza análise completa do texto"""
    
    # Estatísticas básicas
    num_caracteres = len(texto)
    num_caracteres_sem_espacos = len(texto.replace(' ', ''))
    num_palavras = len(texto.split())
    num_paragrafos = len([p for p in texto.split('\n\n') if p.strip()])
    num_frases = len(re.findall(r'[.!?]+', texto))
    num_linhas = len(texto.split('\n'))
    
    # Análise de palavras
    palavras = re.findall(r'\b\w+\b', texto.lower())
    palavras_unicas = len(set(palavras))
    palavras_mais_comuns = Counter(palavras).most_common(10)
    
    # Análise de caracteres
    letras = re.findall(r'[a-zA-ZÀ-ÿ]', texto)
    numeros = re.findall(r'\d', texto)
    pontuacao = re.findall(r'[^\w\s]', texto)
    
    # Métricas de legibilidade
    palavras_por_frase = num_palavras / max(num_frases, 1)
    caracteres_por_palavra = num_caracteres_sem_espacos / max(num_palavras, 1)
    
    # Análise de comprimento de palavras
    comprimentos_palavras = [len(palavra) for palavra in palavras]
    palavra_mais_longa = max(palavras, key=len) if palavras else ""
    palavra_mais_curta = min(palavras, key=len) if palavras else ""
    
    return {
        'estatisticas_basicas': {
            'caracteres': num_caracteres,
            'caracteres_sem_espacos': num_caracteres_sem_espacos,
            'palavras': num_palavras,
            'palavras_unicas': palavras_unicas,
            'paragrafos': num_paragrafos,
            'frases': num_frases,
            'linhas': num_linhas
        },
        'analise_palavras': {
            'mais_comuns': palavras_mais_comuns,
            'mais_longa': palavra_mais_longa,
            'mais_curta': palavra_mais_curta,
            'comprimento_medio': sum(comprimentos_palavras) / len(comprimentos_palavras) if comprimentos_palavras else 0
        },
        'analise_caracteres': {
            'letras': len(letras),
            'numeros': len(numeros),
            'pontuacao': len(pontuacao)
        },
        'metricas_legibilidade': {
            'palavras_por_frase': palavras_por_frase,
            'caracteres_por_palavra': caracteres_por_palavra
        }
    }

def exibir_resultados_analise(texto, resultados):
    """Exibe os resultados da análise de forma organizada"""
    
    st.subheader("📊 Resultados da Análise")
    
    # Estatísticas básicas em métricas
    st.markdown("### 📈 Estatísticas Básicas")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📝 Caracteres", resultados['estatisticas_basicas']['caracteres'])
        st.metric("🔤 Letras", resultados['analise_caracteres']['letras'])
    
    with col2:
        st.metric("📖 Palavras", resultados['estatisticas_basicas']['palavras'])
        st.metric("🔢 Números", resultados['analise_caracteres']['numeros'])
    
    with col3:
        st.metric("📄 Parágrafos", resultados['estatisticas_basicas']['paragrafos'])
        st.metric("❗ Pontuação", resultados['analise_caracteres']['pontuacao'])
    
    with col4:
        st.metric("💭 Frases", resultados['estatisticas_basicas']['frases'])
        st.metric("🆔 Palavras Únicas", resultados['estatisticas_basicas']['palavras_unicas'])
    
    st.divider()
    
    # Análise de palavras
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏆 Palavras Mais Frequentes")
        for i, (palavra, freq) in enumerate(resultados['analise_palavras']['mais_comuns'], 1):
            st.write(f"{i}. **{palavra}** - {freq} ocorrências")
    
    with col2:
        st.markdown("### 📏 Análise de Comprimento")
        st.write(f"**Palavra mais longa:** {resultados['analise_palavras']['mais_longa']} ({len(resultados['analise_palavras']['mais_longa'])} caracteres)")
        st.write(f"**Palavra mais curta:** {resultados['analise_palavras']['mais_curta']} ({len(resultados['analise_palavras']['mais_curta'])} caracteres)")
        st.write(f"**Comprimento médio:** {resultados['analise_palavras']['comprimento_medio']:.1f} caracteres")
    
    st.divider()
    
    # Métricas de legibilidade
    st.markdown("### 📚 Métricas de Legibilidade")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            "Palavras por Frase",
            f"{resultados['metricas_legibilidade']['palavras_por_frase']:.1f}",
            help="Número médio de palavras por frase"
        )
    
    with col2:
        st.metric(
            "Caracteres por Palavra", 
            f"{resultados['metricas_legibilidade']['caracteres_por_palavra']:.1f}",
            help="Número médio de caracteres por palavra"
        )
    
    # Interpretação das métricas
    palavras_por_frase = resultados['metricas_legibilidade']['palavras_por_frase']
    
    if palavras_por_frase < 10:
        legibilidade = "🟢 Muito Fácil"
    elif palavras_por_frase < 15:
        legibilidade = "🟡 Fácil"
    elif palavras_por_frase < 20:
        legibilidade = "🟠 Moderado"
    else:
        legibilidade = "🔴 Difícil"
    
    st.info(f"**Nível de Legibilidade Estimado:** {legibilidade}")
    
    # Análise detalhada expandível
    with st.expander("📋 Análise Detalhada"):
        st.write("**Distribuição de Caracteres:**")
        st.write(f"- Letras: {resultados['analise_caracteres']['letras']} ({resultados['analise_caracteres']['letras']/resultados['estatisticas_basicas']['caracteres']*100:.1f}%)")
        st.write(f"- Números: {resultados['analise_caracteres']['numeros']} ({resultados['analise_caracteres']['numeros']/resultados['estatisticas_basicas']['caracteres']*100:.1f}%)")
        st.write(f"- Pontuação: {resultados['analise_caracteres']['pontuacao']} ({resultados['analise_caracteres']['pontuacao']/resultados['estatisticas_basicas']['caracteres']*100:.1f}%)")
        st.write(f"- Espaços: {resultados['estatisticas_basicas']['caracteres'] - resultados['estatisticas_basicas']['caracteres_sem_espacos']} ({(resultados['estatisticas_basicas']['caracteres'] - resultados['estatisticas_basicas']['caracteres_sem_espacos'])/resultados['estatisticas_basicas']['caracteres']*100:.1f}%)")
        
        st.write("**Diversidade Vocabular:**")
        diversidade = resultados['estatisticas_basicas']['palavras_unicas'] / resultados['estatisticas_basicas']['palavras'] * 100
        st.write(f"- Índice de diversidade: {diversidade:.1f}%")
        
        if diversidade > 70:
            st.write("- 🟢 Vocabulário muito diversificado")
        elif diversidade > 50:
            st.write("- 🟡 Vocabulário moderadamente diversificado")
        else:
            st.write("- 🟠 Vocabulário com repetições frequentes")
