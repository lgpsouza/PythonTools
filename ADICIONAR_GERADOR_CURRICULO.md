# 💼 Como Adicionar o Gerador de Currículo LinkedIn

Este guia mostra como integrar o **Gerador de Currículo LinkedIn** ao seu PythonTools.

## 🎯 O que esta ferramenta faz

- **Extrai texto** de PDFs do perfil LinkedIn
- **Identifica seções** automaticamente (nome, experiência, educação, etc.)
- **Formata em Markdown** limpo e profissional
- **Permite download** do currículo formatado
- **Mostra prévia** do resultado

## 📋 Pré-requisitos

### 1. Instalar dependência adicional
```bash
pip install pdfplumber
```

### 2. Verificar instalação
```bash
python -c "import pdfplumber; print('✅ pdfplumber instalado')"
```

## 🔧 Passos para Integração

### **Passo 1: O arquivo já está criado**
✅ `scripts/gerador_curriculo_linkedin.py` - Já implementado e testado

### **Passo 2: Adicionar ao menu (app.py)**

Localizar esta seção:
```python
script_selecionado = st.selectbox(
    "Escolha uma ferramenta:",
    [
        "🏠 Página Inicial",
        "🎯 Saudação Personalizada", 
        "🧮 Calculadora Simples",
        "🔐 Gerador de Senhas",
        "📝 Analisador de Texto",
        "💼 Gerador de Currículo LinkedIn"  # ← ADICIONAR ESTA LINHA
    ],
    key="script_selector"
)
```

### **Passo 3: Adicionar importação (app.py)**

Localizar esta linha:
```python
from scripts import saudacao, calculadora, gerador_senhas, analisador_texto
```

Alterar para:
```python
from scripts import saudacao, calculadora, gerador_senhas, analisador_texto, gerador_curriculo_linkedin
```

### **Passo 4: Adicionar rota (app.py)**

Localizar a seção de roteamento e adicionar:
```python
elif script_selecionado == "💼 Gerador de Currículo LinkedIn":
    gerador_curriculo_linkedin.executar_script()
```

### **Passo 5: Atualizar página inicial (app.py)**

Na função `mostrar_pagina_inicial()`, atualizar a métrica:
```python
with col1:
    st.metric("🛠️ Ferramentas", "5", delta="Ativas")  # Era 4, agora 5
```

E adicionar um novo card (opcional):
```python
# Adicionar após os cards existentes
with col1:  # ou col2, dependendo do layout
    with st.container():
        st.subheader("💼 Gerador de Currículo LinkedIn")
        st.markdown("""
        **Funcionalidade:**
        Converte perfil LinkedIn (PDF) em currículo Markdown formatado.
        
        **Conceitos demonstrados:**
        - Upload de arquivos
        - Processamento de PDFs
        - Análise de texto
        - Geração de documentos
        
        **Nível:** Intermediário/Avançado
        """)
        if st.button("Usar Ferramenta", key="btn_curriculo"):
            st.session_state.script_selector = "💼 Gerador de Currículo LinkedIn"
            st.rerun()
```

## 🧪 Teste Completo

### 1. Testar importação
```bash
cd PythonTools
python -c "
import sys
sys.path.append('scripts')
import gerador_curriculo_linkedin
print('✅ Importação bem-sucedida')
"
```

### 2. Testar aplicação completa
```bash
streamlit run app.py
```

### 3. Verificar no navegador
- ✅ Nova opção aparece no menu
- ✅ Ferramenta carrega sem erros
- ✅ Interface está funcionando

## 📄 Como usar a ferramenta

### Para o usuário final:

1. **Exportar perfil do LinkedIn:**
   - Acessar perfil no LinkedIn
   - Clicar em "Mais" → "Salvar como PDF"
   - Ou usar Ctrl+P → "Salvar como PDF"

2. **Usar a ferramenta:**
   - Fazer upload do PDF
   - Clicar em "Processar Perfil LinkedIn"
   - Visualizar resultado
   - Baixar arquivo Markdown

3. **Usar o resultado:**
   - GitHub Pages
   - Converter para PDF
   - Sites de portfólio
   - Editar manualmente

## 🔍 Funcionalidades Técnicas

### Extração de PDF
- Usa `pdfplumber` para extrair texto
- Processa múltiplas páginas
- Lida com diferentes formatos de PDF

### Identificação Inteligente
- Reconhece nome e título automaticamente
- Identifica seções por palavras-chave
- Filtra informações irrelevantes

### Formatação Markdown
- Estrutura hierárquica com cabeçalhos
- Emojis para melhor visualização
- Seções organizadas logicamente

### Interface Streamlit
- Upload de arquivos nativo
- Processamento com feedback visual
- Download direto do resultado
- Prévia do conteúdo

## 🚨 Possíveis Problemas

### Erro: "ModuleNotFoundError: No module named 'pdfplumber'"
**Solução:** Instalar dependência
```bash
pip install pdfplumber
```

### Erro: "Não foi possível extrair texto do PDF"
**Possíveis causas:**
- PDF protegido ou criptografado
- PDF escaneado (imagem, não texto)
- Arquivo corrompido

**Solução:** Verificar se o PDF contém texto selecionável

### PDF muito grande
**Solução:** A ferramenta já lida com arquivos grandes, mas pode demorar mais para processar

## 📊 Exemplo de Resultado

### Entrada (PDF do LinkedIn):
```
João Silva
Desenvolvedor Full Stack | Python | React
São Paulo, SP
joao.silva@email.com

Experience:
Senior Developer at Tech Company
- Desenvolvimento de aplicações web
- Liderança de equipe

Education:
Bacharelado em Ciência da Computação
Universidade XYZ
```

### Saída (Markdown):
```markdown
# João Silva
**Desenvolvedor Full Stack | Python | React**

## 📧 Contato
- joao.silva@email.com
- São Paulo, SP

## 💼 Experiência Profissional
### Senior Developer at Tech Company
- Desenvolvimento de aplicações web
- Liderança de equipe

## 🎓 Formação
- Bacharelado em Ciência da Computação
- Universidade XYZ

---
*Currículo gerado automaticamente em 28/09/2025 às 15:30*
```

## ✅ Checklist Final

- [ ] `pdfplumber` instalado
- [ ] Arquivo `gerador_curriculo_linkedin.py` em `scripts/`
- [ ] Adicionado ao menu do `app.py`
- [ ] Importação adicionada ao `app.py`
- [ ] Rota criada no roteamento
- [ ] Métrica atualizada na página inicial
- [ ] Testado funcionamento completo
- [ ] `requirements.txt` atualizado

## 🎉 Pronto!

Agora você tem uma ferramenta completa para converter perfis LinkedIn em currículos Markdown profissionais!
