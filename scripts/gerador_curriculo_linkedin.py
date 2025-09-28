import streamlit as st
import pdfplumber
import re
import os
from datetime import datetime

def executar_script():
    """
    Script de Gerador de Currículo LinkedIn
    
    Este script demonstra:
    - Upload e processamento de arquivos PDF
    - Extração de texto de documentos
    - Formatação automática de conteúdo
    - Geração de arquivos Markdown
    - Download de arquivos processados
    """
    
    st.header("💼 Script: Gerador de Currículo LinkedIn")
    
    st.markdown("""
    **Objetivo:** Transformar seu perfil do LinkedIn (PDF) em um currículo limpo e formatado em Markdown.
    
    **Funcionalidades:**
    - Upload de PDF do perfil LinkedIn
    - Extração automática de texto
    - Formatação inteligente em seções
    - Geração de arquivo Markdown
    - Download do currículo formatado
    - Prévia do resultado
    """)
    
    # Instruções para o usuário
    with st.expander("📋 Como usar esta ferramenta"):
        st.markdown("""
        ### Passo a passo:
        
        1. **Exportar perfil do LinkedIn:**
           - Acesse seu perfil no LinkedIn
           - Clique em "Mais" → "Salvar como PDF"
           - Ou use Ctrl+P → "Salvar como PDF"
        
        2. **Upload do arquivo:**
           - Use o botão abaixo para fazer upload do PDF
           - Aguarde o processamento
        
        3. **Revisar e baixar:**
           - Visualize o resultado
           - Faça download do arquivo Markdown
           - Use o Markdown em sites, GitHub, etc.
        """)
    
    # Upload do arquivo PDF
    st.subheader("📁 Upload do Perfil LinkedIn")
    
    uploaded_file = st.file_uploader(
        "Escolha o arquivo PDF do seu perfil LinkedIn:",
        type=['pdf'],
        help="Faça upload do PDF exportado do seu perfil LinkedIn",
        key="linkedin_pdf"
    )
    
    if uploaded_file is not None:
        # Salvar arquivo temporariamente
        temp_path = salvar_arquivo_temporario(uploaded_file)
        
        # Mostrar informações do arquivo
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("📄 Nome do Arquivo", uploaded_file.name)
        
        with col2:
            tamanho_mb = uploaded_file.size / (1024 * 1024)
            st.metric("📊 Tamanho", f"{tamanho_mb:.2f} MB")
        
        with col3:
            st.metric("📅 Data Upload", datetime.now().strftime("%d/%m/%Y"))
        
        # Botão para processar
        if st.button("🔄 Processar Perfil LinkedIn", type="primary"):
            with st.spinner("Extraindo dados do PDF..."):
                try:
                    # Extrair texto do PDF
                    texto_extraido = extrair_dados_linkedin(temp_path)
                    
                    if texto_extraido.strip():
                        st.success("✅ Texto extraído com sucesso!")
                        
                        # Processar e formatar o texto
                        with st.spinner("Formatando currículo..."):
                            markdown_formatado = criar_curriculo_markdown(texto_extraido)
                            
                            # Salvar arquivo Markdown
                            nome_arquivo = f"curriculo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
                            caminho_markdown = salvar_markdown(markdown_formatado, nome_arquivo)
                            
                            # Exibir resultados
                            exibir_resultados(texto_extraido, markdown_formatado, caminho_markdown, nome_arquivo)
                    
                    else:
                        st.error("❌ Não foi possível extrair texto do PDF. Verifique se o arquivo está correto.")
                
                except Exception as e:
                    st.error(f"❌ Erro ao processar o arquivo: {str(e)}")
                
                finally:
                    # Limpar arquivo temporário
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
    
    else:
        # Estado inicial - mostrar exemplo
        st.info("👆 Faça upload do PDF do seu perfil LinkedIn para começar!")
        
        # Exemplo de resultado
        st.subheader("📋 Exemplo de Resultado")
        
        exemplo_markdown = """# João Silva
**Desenvolvedor Full Stack | Python | React**

## 📧 Contato
- **Email:** joao.silva@email.com
- **LinkedIn:** linkedin.com/in/joaosilva
- **Localização:** São Paulo, SP

## 💼 Experiência Profissional

### Desenvolvedor Senior - Tech Company (2022 - Presente)
- Desenvolvimento de aplicações web com Python e React
- Liderança de equipe de 5 desenvolvedores
- Implementação de arquiteturas escaláveis

### Desenvolvedor Pleno - StartupXYZ (2020 - 2022)
- Criação de APIs REST com Django
- Desenvolvimento frontend com React
- Integração com serviços AWS

## 🎓 Formação
- **Bacharelado em Ciência da Computação** - Universidade XYZ (2016-2020)

## 🛠️ Habilidades
- **Linguagens:** Python, JavaScript, TypeScript
- **Frameworks:** Django, React, Node.js
- **Banco de Dados:** PostgreSQL, MongoDB
- **Cloud:** AWS, Docker, Kubernetes"""
        
        st.code(exemplo_markdown, language="markdown")

def salvar_arquivo_temporario(uploaded_file):
    """Salva o arquivo enviado temporariamente"""
    temp_dir = "/tmp"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)
    
    temp_path = os.path.join(temp_dir, f"temp_{uploaded_file.name}")
    
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    return temp_path

def extrair_dados_linkedin(pdf_path):
    """Extrai texto do PDF do LinkedIn usando pdfplumber"""
    texto_completo = ""
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for pagina in pdf.pages:
                texto_pagina = pagina.extract_text()
                if texto_pagina:
                    texto_completo += texto_pagina + "\n"
        
        return texto_completo
    
    except Exception as e:
        raise Exception(f"Erro ao extrair texto do PDF: {str(e)}")

def criar_curriculo_markdown(texto):
    """Converte o texto extraído em um currículo formatado em Markdown"""
    
    # Limpar e normalizar o texto
    linhas = [linha.strip() for linha in texto.split('\n') if linha.strip()]
    
    # Identificar seções principais
    secoes = identificar_secoes(linhas)
    
    # Gerar Markdown formatado
    markdown = gerar_markdown_formatado(secoes)
    
    return markdown

def identificar_secoes(linhas):
    """Identifica e organiza as seções do perfil LinkedIn"""
    
    secoes = {
        'nome': '',
        'titulo': '',
        'contato': [],
        'resumo': [],
        'experiencia': [],
        'educacao': [],
        'habilidades': [],
        'outros': []
    }
    
    secao_atual = 'outros'
    
    # Palavras-chave para identificar seções
    palavras_chave = {
        'experiencia': ['experience', 'experiência', 'trabalho', 'emprego', 'cargo'],
        'educacao': ['education', 'educação', 'formação', 'universidade', 'faculdade'],
        'habilidades': ['skills', 'habilidades', 'competências', 'tecnologias'],
        'contato': ['contact', 'contato', 'email', 'telefone', 'linkedin']
    }
    
    for i, linha in enumerate(linhas):
        linha_lower = linha.lower()
        
        # Identificar nome (geralmente primeira linha significativa)
        if i < 3 and len(linha.split()) <= 4 and not any(char.isdigit() for char in linha):
            if not secoes['nome'] and linha.replace(' ', '').isalpha():
                secoes['nome'] = linha
                continue
        
        # Identificar título profissional
        if not secoes['titulo'] and i < 5:
            if any(palavra in linha_lower for palavra in ['developer', 'engineer', 'manager', 'analyst', 'designer']):
                secoes['titulo'] = linha
                continue
        
        # Identificar seções por palavras-chave
        for secao, palavras in palavras_chave.items():
            if any(palavra in linha_lower for palavra in palavras):
                secao_atual = secao
                if linha not in secoes[secao]:
                    secoes[secao].append(linha)
                continue
        
        # Adicionar linha à seção atual
        if linha not in secoes[secao_atual]:
            secoes[secao_atual].append(linha)
    
    return secoes

def gerar_markdown_formatado(secoes):
    """Gera o Markdown formatado a partir das seções identificadas"""
    
    markdown = ""
    
    # Nome e título
    if secoes['nome']:
        markdown += f"# {secoes['nome']}\n"
    
    if secoes['titulo']:
        markdown += f"**{secoes['titulo']}**\n\n"
    
    # Contato
    if secoes['contato']:
        markdown += "## 📧 Contato\n"
        for item in secoes['contato'][:5]:  # Limitar a 5 itens
            if '@' in item or 'linkedin' in item.lower() or 'telefone' in item.lower():
                markdown += f"- {item}\n"
        markdown += "\n"
    
    # Resumo
    if secoes['resumo']:
        markdown += "## 📝 Resumo\n"
        for item in secoes['resumo'][:3]:  # Limitar resumo
            markdown += f"{item}\n\n"
    
    # Experiência
    if secoes['experiencia']:
        markdown += "## 💼 Experiência Profissional\n"
        for item in secoes['experiencia']:
            if len(item) > 10:  # Filtrar linhas muito curtas
                markdown += f"### {item}\n"
        markdown += "\n"
    
    # Educação
    if secoes['educacao']:
        markdown += "## 🎓 Formação\n"
        for item in secoes['educacao']:
            if len(item) > 5:
                markdown += f"- {item}\n"
        markdown += "\n"
    
    # Habilidades
    if secoes['habilidades']:
        markdown += "## 🛠️ Habilidades\n"
        for item in secoes['habilidades']:
            if len(item) > 3:
                markdown += f"- {item}\n"
        markdown += "\n"
    
    # Outros (informações adicionais)
    outros_filtrados = [item for item in secoes['outros'] if len(item) > 10]
    if outros_filtrados:
        markdown += "## 📋 Informações Adicionais\n"
        for item in outros_filtrados[:5]:  # Limitar a 5 itens
            markdown += f"- {item}\n"
        markdown += "\n"
    
    # Rodapé
    markdown += "---\n"
    markdown += f"*Currículo gerado automaticamente em {datetime.now().strftime('%d/%m/%Y às %H:%M')}*\n"
    
    return markdown

def salvar_markdown(conteudo, nome_arquivo):
    """Salva o conteúdo Markdown em arquivo"""
    caminho = f"/tmp/{nome_arquivo}"
    
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo)
    
    return caminho

def exibir_resultados(texto_original, markdown_formatado, caminho_arquivo, nome_arquivo):
    """Exibe os resultados do processamento"""
    
    st.subheader("✅ Processamento Concluído!")
    
    # Estatísticas
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📄 Linhas Originais", len(texto_original.split('\n')))
    
    with col2:
        st.metric("📝 Linhas Markdown", len(markdown_formatado.split('\n')))
    
    with col3:
        st.metric("📊 Tamanho Final", f"{len(markdown_formatado)} chars")
    
    # Abas para visualização
    tab1, tab2 = st.tabs(["📋 Currículo Formatado", "📄 Texto Original"])
    
    with tab1:
        st.markdown("### Prévia do Currículo:")
        st.markdown(markdown_formatado)
        
        # Botão de download
        st.download_button(
            label="📥 Baixar Currículo (Markdown)",
            data=markdown_formatado,
            file_name=nome_arquivo,
            mime="text/markdown",
            type="primary"
        )
    
    with tab2:
        st.markdown("### Texto Extraído do PDF:")
        st.text_area(
            "Texto original:",
            value=texto_original[:2000] + "..." if len(texto_original) > 2000 else texto_original,
            height=300,
            disabled=True
        )
    
    # Dicas de uso
    with st.expander("💡 Como usar o arquivo Markdown"):
        st.markdown("""
        ### Opções de uso do seu currículo:
        
        1. **GitHub Pages:**
           - Crie um repositório no GitHub
           - Faça upload do arquivo .md
           - Ative GitHub Pages
        
        2. **Converter para PDF:**
           - Use ferramentas como Pandoc
           - Ou sites como Markdown to PDF
        
        3. **Sites de portfólio:**
           - Jekyll, Hugo, Gatsby
           - Muitos suportam Markdown nativamente
        
        4. **Edição:**
           - Abra em qualquer editor de texto
           - Personalize seções e formatação
           - Adicione links e imagens
        """)

# Função para testar o script isoladamente
if __name__ == "__main__":
    executar_script()
