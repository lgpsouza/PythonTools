import streamlit as st
import importlib.util
import sys
import os

# Configuração da página
st.set_page_config(
    page_title="PythonTools - Coleção de Scripts Python",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Adicionar pasta scripts ao path
sys.path.append(os.path.join(os.path.dirname(__file__), 'scripts'))

# Importar módulos dos scripts
from scripts import saudacao, calculadora, gerador_senhas, analisador_texto, gerador_curriculo_linkedin

def main():
    """Função principal da aplicação"""
    
    # Sidebar para navegação
    with st.sidebar:
        st.title("🛠️ PythonTools")
        st.markdown("*Coleção de Scripts Python*")
        st.markdown("---")
        
        # Menu de seleção de scripts
        script_selecionado = st.selectbox(
            "Escolha uma ferramenta:",
            [
                "🏠 Página Inicial",
                "🎯 Saudação Personalizada", 
                "🧮 Calculadora Simples",
                "🔐 Gerador de Senhas",
                "📝 Analisador de Texto",
                "💼 Gerador de Currículo LinkedIn"
            ],
            key="script_selector"
        )
        
        st.markdown("---")
        
        # Informações sobre o projeto
        st.markdown("""
        ### 📚 Sobre o PythonTools
        
        Uma coleção de ferramentas Python 
        práticas e interativas para 
        aprendizado e uso cotidiano.
        
        **Tecnologias:**
        - Python 3.11
        - Streamlit
        - PDFplumber
        
        **Objetivo:**
        Demonstrar conceitos de programação 
        através de ferramentas úteis.
        """)
        
        # Informações do repositório
        st.markdown("---")
        st.markdown("""
        ### 🔗 Repositório
        
        Este projeto está disponível no Git 
        para colaboração e aprendizado.
        
        **Status:** Em desenvolvimento ativo
        **Ferramentas:** 5 ativas
        """)
    
    # Conteúdo principal baseado na seleção
    if script_selecionado == "🏠 Página Inicial":
        mostrar_pagina_inicial()
    elif script_selecionado == "🎯 Saudação Personalizada":
        saudacao.executar_script()
    elif script_selecionado == "🧮 Calculadora Simples":
        calculadora.executar_script()
    elif script_selecionado == "🔐 Gerador de Senhas":
        gerador_senhas.executar_script()
    elif script_selecionado == "📝 Analisador de Texto":
        analisador_texto.executar_script()
    elif script_selecionado == "💼 Gerador de Currículo LinkedIn":
        gerador_curriculo_linkedin.executar_script()

def mostrar_pagina_inicial():
    """Exibe a página inicial do PythonTools"""
    
    # Cabeçalho principal
    st.title("🛠️ PythonTools")
    st.subheader("*Coleção de Scripts Python Interativos*")
    
    st.markdown("""
    Bem-vindo ao **PythonTools**! Esta é uma coleção de ferramentas Python práticas e interativas, 
    desenvolvidas para demonstrar conceitos de programação e fornecer utilidades úteis para o dia a dia.
    
    Cada ferramenta foi cuidadosamente projetada com interface amigável e funcionalidades robustas.
    """)
    
    # Estatísticas do projeto
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🛠️ Ferramentas", "5", delta="Ativas")
    
    with col2:
        st.metric("🔧 Tecnologias", "3", delta="Python + Streamlit + PDFplumber")
    
    with col3:
        st.metric("📚 Conceitos", "20+", delta="Demonstrados")
    
    with col4:
        st.metric("🎯 Complexidade", "Variada", delta="Iniciante → Avançado")
    
    st.divider()
    
    # Seção de ferramentas disponíveis
    st.header("🚀 Ferramentas Disponíveis")
    
    st.markdown("""
    **💡 Como usar:** Selecione uma ferramenta no menu lateral para começar. 
    Cada ferramenta inclui instruções detalhadas e exemplos práticos.
    """)
    
    # Primeira linha de cards
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.subheader("🎯 Saudação Personalizada")
            st.markdown("""
            **Funcionalidade:**
            Gera saudações personalizadas com diferentes estilos e opções.
            
            **Conceitos demonstrados:**
            - Entrada e validação de dados
            - Processamento de strings
            - Interface interativa
            - Opções configuráveis
            
            **Nível:** Iniciante
            """)
            st.info("👈 Use o menu lateral para acessar esta ferramenta")
    
    with col2:
        with st.container():
            st.subheader("🧮 Calculadora Simples")
            st.markdown("""
            **Funcionalidade:**
            Calculadora completa com operações básicas e avançadas.
            
            **Conceitos demonstrados:**
            - Operações matemáticas
            - Tratamento de erros
            - Interface com abas
            - Histórico de operações
            
            **Nível:** Iniciante/Intermediário
            """)
            st.info("👈 Use o menu lateral para acessar esta ferramenta")
    
    # Segunda linha de cards
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.subheader("🔐 Gerador de Senhas")
            st.markdown("""
            **Funcionalidade:**
            Gerador de senhas seguras com critérios personalizáveis.
            
            **Conceitos demonstrados:**
            - Geração criptográfica
            - Validação de segurança
            - Análise de força
            - Interface avançada
            
            **Nível:** Intermediário
            """)
            st.info("👈 Use o menu lateral para acessar esta ferramenta")
    
    with col2:
        with st.container():
            st.subheader("📝 Analisador de Texto")
            st.markdown("""
            **Funcionalidade:**
            Análise estatística completa de textos com métricas detalhadas.
            
            **Conceitos demonstrados:**
            - Expressões regulares
            - Análise estatística
            - Processamento de texto
            - Visualização de dados
            
            **Nível:** Intermediário/Avançado
            """)
            st.info("👈 Use o menu lateral para acessar esta ferramenta")
    
    # Terceira linha - Nova ferramenta
    st.markdown("### 🆕 Nova Ferramenta")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container():
            st.subheader("💼 Gerador de Currículo LinkedIn")
            st.markdown("""
            **Funcionalidade:**
            Converte perfil LinkedIn (PDF) em currículo Markdown formatado e profissional.
            
            **Conceitos demonstrados:**
            - Upload e processamento de arquivos
            - Extração de texto de PDFs
            - Análise e formatação inteligente
            - Geração de documentos
            - Download de arquivos
            
            **Nível:** Intermediário/Avançado
            """)
            st.info("👈 Use o menu lateral para acessar esta ferramenta")
    
    with col2:
        # Espaço para futuras ferramentas
        with st.container():
            st.subheader("🔜 Próxima Ferramenta")
            st.markdown("""
            **Em desenvolvimento:**
            
            Sugestões para próximas ferramentas:
            - 📏 Conversor de Unidades
            - 🔢 Contador de Caracteres  
            - 📊 Gerador de QR Code
            - 📅 Calculadora de Datas
            
            **Contribua:**
            Sugira novas ferramentas ou contribua 
            com o desenvolvimento!
            """)
    
    st.divider()
    
    # Seção sobre o desenvolvimento
    st.header("💻 Sobre o Desenvolvimento")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 Metodologia de Desenvolvimento
        
        Cada ferramenta segue um processo estruturado:
        
        1. **Análise de Requisitos**: Identificação da necessidade
        2. **Design da Interface**: Planejamento da experiência do usuário
        3. **Implementação**: Desenvolvimento com boas práticas
        4. **Validação**: Testes e tratamento de erros
        5. **Documentação**: Explicação clara das funcionalidades
        6. **Refinamento**: Melhorias baseadas no uso
        """)
    
    with col2:
        st.markdown("""
        ### 🔧 Stack Tecnológico
        
        **Core:**
        - **Python 3.11**: Linguagem principal
        - **Streamlit**: Framework para interfaces web
        - **PDFplumber**: Processamento de documentos PDF
        
        **Bibliotecas:**
        - **math**: Operações matemáticas avançadas
        - **random/secrets**: Geração segura de dados
        - **string**: Manipulação de strings
        - **re**: Expressões regulares
        - **collections**: Estruturas de dados especializadas
        - **datetime**: Manipulação de datas e horários
        
        **Práticas:**
        - Modularização de código
        - Documentação inline
        - Tratamento de exceções
        - Validação de entrada
        - Testes automatizados
        """)
    
    # Seção de roadmap
    st.divider()
    st.header("🗺️ Roadmap de Desenvolvimento")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 📋 Próximas Ferramentas
        - **Conversor de Unidades** ⚡
        - **Contador de Caracteres** ⚡
        - **Gerador de QR Code**
        - **Calculadora de Datas**
        - **Validador de CPF/CNPJ**
        - **Encurtador de URLs**
        """)
    
    with col2:
        st.markdown("""
        ### 📊 Funcionalidades Planejadas
        - **Exportação de Resultados**
        - **Histórico Persistente**
        - **Temas Personalizáveis**
        - **API REST**
        - **Modo Offline**
        - **Integração com APIs**
        """)
    
    with col3:
        st.markdown("""
        ### 🚀 Melhorias Técnicas
        - **Testes Automatizados** ✅
        - **Deploy Automatizado**
        - **Monitoramento**
        - **Performance**
        - **Documentação API**
        - **Containerização**
        """)
    
    # Seção de estatísticas
    st.divider()
    st.header("📊 Estatísticas do Projeto")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📝 Linhas de Código", "1500+", delta="Python")
    
    with col2:
        st.metric("📁 Arquivos", "15+", delta="Organizados")
    
    with col3:
        st.metric("🧪 Testes", "100%", delta="Aprovação")
    
    with col4:
        st.metric("📚 Documentação", "Completa", delta="Atualizada")
    
    # Rodapé
    st.divider()
    st.markdown("""
    ---
    **💡 Como usar:** Selecione uma ferramenta no menu lateral para começar. Cada ferramenta 
    inclui instruções detalhadas e exemplos práticos para facilitar o uso.
    
    **🔄 Atualizações:** Este projeto está em desenvolvimento ativo. Novas ferramentas e 
    funcionalidades são adicionadas regularmente.
    
    **🤝 Contribuições:** Sinta-se à vontade para sugerir melhorias, reportar bugs ou 
    contribuir com novas ferramentas!
    """)

if __name__ == "__main__":
    main()
