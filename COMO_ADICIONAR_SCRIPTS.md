# 🔧 Como Adicionar Novos Scripts ao PythonTools

Este guia mostra **exatamente** como adicionar novas ferramentas ao seu PythonTools de forma rápida e padronizada.

## 🚀 Processo em 5 Passos Simples

### **Passo 1: Criar o Arquivo do Script**
### **Passo 2: Implementar a Função Padrão**
### **Passo 3: Adicionar ao Menu de Navegação**
### **Passo 4: Criar a Rota no app.py**
### **Passo 5: Testar o Funcionamento**

---

## 📝 **Passo 1: Criar o Arquivo do Script**

```bash
# Navegar para a pasta scripts
cd PythonTools/scripts

# Criar novo arquivo (substitua 'meu_script' pelo nome desejado)
touch meu_script.py

# Ou criar diretamente com editor
nano meu_script.py
```

**Convenção de Nomenclatura:**
- Use `snake_case` (letras minúsculas com underscore)
- Nome descritivo: `conversor_unidades.py`, `gerador_qrcode.py`
- Evite espaços e caracteres especiais

---

## 🏗️ **Passo 2: Implementar a Função Padrão**

### Template Básico
```python
# scripts/meu_script.py
import streamlit as st

def executar_script():
    """
    OBRIGATÓRIO: Função principal do script
    Esta função será chamada pelo app.py
    """
    
    # Cabeçalho da ferramenta
    st.header("🔧 Meu Novo Script")
    
    # Descrição da ferramenta
    st.markdown("""
    **Objetivo:** Descreva o que sua ferramenta faz.
    
    **Funcionalidades:**
    - Lista das principais funcionalidades
    - O que o usuário pode fazer
    """)
    
    # Interface da ferramenta
    entrada = st.text_input("Digite algo:")
    
    # Botão de ação
    if st.button("Executar", type="primary"):
        if entrada.strip():
            resultado = processar_dados(entrada)
            st.success(f"Resultado: {resultado}")
        else:
            st.warning("Por favor, digite algo!")

def processar_dados(entrada):
    """
    Função auxiliar com a lógica específica do seu script
    """
    # Sua lógica aqui
    return f"Processado: {entrada.upper()}"

# Teste opcional (para testar o script isoladamente)
if __name__ == "__main__":
    executar_script()
```

### Exemplo Prático: Conversor de Temperatura
```python
# scripts/conversor_temperatura.py
import streamlit as st

def executar_script():
    """Conversor de Temperatura"""
    
    st.header("🌡️ Conversor de Temperatura")
    
    st.markdown("""
    **Objetivo:** Converter temperaturas entre Celsius, Fahrenheit e Kelvin.
    
    **Funcionalidades:**
    - Conversão entre todas as escalas
    - Validação de entrada
    - Resultados precisos
    """)
    
    # Interface
    col1, col2 = st.columns(2)
    
    with col1:
        temperatura = st.number_input("Temperatura:", value=0.0)
        escala_origem = st.selectbox("De:", ["Celsius", "Fahrenheit", "Kelvin"])
    
    with col2:
        escala_destino = st.selectbox("Para:", ["Celsius", "Fahrenheit", "Kelvin"])
    
    if st.button("Converter", type="primary"):
        if escala_origem != escala_destino:
            resultado = converter_temperatura(temperatura, escala_origem, escala_destino)
            st.success(f"{temperatura}° {escala_origem} = {resultado:.2f}° {escala_destino}")
        else:
            st.info("Selecione escalas diferentes para conversão.")

def converter_temperatura(temp, origem, destino):
    """Lógica de conversão de temperatura"""
    
    # Converter para Celsius primeiro
    if origem == "Fahrenheit":
        celsius = (temp - 32) * 5/9
    elif origem == "Kelvin":
        celsius = temp - 273.15
    else:
        celsius = temp
    
    # Converter de Celsius para destino
    if destino == "Fahrenheit":
        return celsius * 9/5 + 32
    elif destino == "Kelvin":
        return celsius + 273.15
    else:
        return celsius
```

---

## 🧭 **Passo 3: Adicionar ao Menu de Navegação**

Edite o arquivo `app.py`:

```python
# Localizar esta seção no app.py:
script_selecionado = st.selectbox(
    "Escolha uma ferramenta:",
    [
        "🏠 Página Inicial",
        "🎯 Saudação Personalizada", 
        "🧮 Calculadora Simples",
        "🔐 Gerador de Senhas",
        "📝 Analisador de Texto",
        "🌡️ Conversor de Temperatura"  # ← ADICIONAR AQUI
    ],
    key="script_selector"
)
```

**Dicas para o Menu:**
- Use emoji descritivo no início
- Nome claro e conciso
- Mantenha ordem lógica (básico → avançado)

---

## 🔀 **Passo 4: Criar a Rota no app.py**

### 4.1 Adicionar Importação
```python
# No início do app.py, adicionar:
from scripts import saudacao, calculadora, gerador_senhas, analisador_texto, conversor_temperatura
#                                                                            ↑ ADICIONAR AQUI
```

### 4.2 Adicionar Rota no Sistema
```python
# Localizar a seção de roteamento e adicionar:
elif script_selecionado == "🌡️ Conversor de Temperatura":
    conversor_temperatura.executar_script()
```

### Exemplo Completo da Seção de Roteamento:
```python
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
elif script_selecionado == "🌡️ Conversor de Temperatura":  # ← NOVA ROTA
    conversor_temperatura.executar_script()
```

---

## 🧪 **Passo 5: Testar o Funcionamento**

### 5.1 Teste Isolado do Script
```bash
# Testar apenas o novo script
cd scripts
streamlit run conversor_temperatura.py

# Verificar se:
# - Interface carrega corretamente
# - Funcionalidade básica funciona
# - Não há erros de sintaxe
```

### 5.2 Teste Integrado
```bash
# Testar na aplicação completa
cd ..
streamlit run app.py

# Verificar se:
# - Novo item aparece no menu
# - Navegação funciona
# - Script carrega sem erros
# - Interface está consistente
```

### 5.3 Teste de Importação
```python
# Criar teste rápido
python3 -c "
import sys
sys.path.append('scripts')
import conversor_temperatura
print('✅ Importação bem-sucedida!')
"
```

---

## 📋 **Checklist Completo**

### Antes de Começar:
- [ ] Definir claramente o objetivo do script
- [ ] Escolher nome descritivo
- [ ] Planejar interface básica

### Durante a Implementação:
- [ ] Criar arquivo em `scripts/`
- [ ] Implementar função `executar_script()`
- [ ] Adicionar ao menu do `app.py`
- [ ] Criar rota no roteamento
- [ ] Adicionar importação

### Após Implementação:
- [ ] Testar script isoladamente
- [ ] Testar na aplicação completa
- [ ] Verificar navegação
- [ ] Validar interface
- [ ] Documentar se necessário

---

## 🎨 **Templates Prontos para Usar**

### Template 1: Ferramenta de Texto
```python
import streamlit as st

def executar_script():
    st.header("📝 Processador de Texto")
    
    texto = st.text_area("Digite seu texto:")
    opcao = st.selectbox("Operação:", ["Maiúscula", "Minúscula", "Título"])
    
    if st.button("Processar"):
        if texto:
            if opcao == "Maiúscula":
                resultado = texto.upper()
            elif opcao == "Minúscula":
                resultado = texto.lower()
            else:
                resultado = texto.title()
            
            st.success(resultado)
```

### Template 2: Ferramenta de Cálculo
```python
import streamlit as st

def executar_script():
    st.header("🔢 Calculadora Especial")
    
    numero = st.number_input("Digite um número:", value=0.0)
    operacao = st.selectbox("Operação:", ["Quadrado", "Cubo", "Raiz"])
    
    if st.button("Calcular"):
        if operacao == "Quadrado":
            resultado = numero ** 2
        elif operacao == "Cubo":
            resultado = numero ** 3
        else:
            resultado = numero ** 0.5
        
        st.success(f"Resultado: {resultado}")
```

### Template 3: Ferramenta com Validação
```python
import streamlit as st

def executar_script():
    st.header("✅ Validador")
    
    entrada = st.text_input("Digite algo:")
    
    if st.button("Validar"):
        if validar_entrada(entrada):
            resultado = processar(entrada)
            st.success(f"Válido! Resultado: {resultado}")
        else:
            st.error("Entrada inválida!")

def validar_entrada(entrada):
    return len(entrada) > 3

def processar(entrada):
    return entrada.strip().title()
```

---

## 🚨 **Erros Comuns e Soluções**

### Erro 1: "ModuleNotFoundError"
```
❌ Problema: Script não é encontrado
✅ Solução: Verificar nome do arquivo e importação
```

### Erro 2: "AttributeError: module has no attribute 'executar_script'"
```
❌ Problema: Função executar_script() não existe
✅ Solução: Implementar a função obrigatória
```

### Erro 3: Script não aparece no menu
```
❌ Problema: Não foi adicionado ao selectbox
✅ Solução: Adicionar item na lista do menu
```

### Erro 4: Menu aparece mas não carrega
```
❌ Problema: Falta rota no roteamento
✅ Solução: Adicionar elif no sistema de rotas
```

---

## 🎯 **Exemplo Completo: Adicionando Gerador de QR Code**

### 1. Criar o arquivo
```python
# scripts/gerador_qrcode.py
import streamlit as st

def executar_script():
    st.header("📱 Gerador de QR Code")
    
    st.markdown("""
    **Objetivo:** Gerar códigos QR para textos e URLs.
    """)
    
    texto = st.text_area("Digite o texto ou URL:")
    
    if st.button("Gerar QR Code"):
        if texto:
            # Aqui você implementaria a geração do QR Code
            st.success("QR Code gerado com sucesso!")
            st.info(f"Conteúdo: {texto}")
        else:
            st.warning("Digite algo para gerar o QR Code!")
```

### 2. Adicionar ao menu (app.py)
```python
"📱 Gerador de QR Code"  # Adicionar na lista
```

### 3. Adicionar importação (app.py)
```python
from scripts import ..., gerador_qrcode
```

### 4. Adicionar rota (app.py)
```python
elif script_selecionado == "📱 Gerador de QR Code":
    gerador_qrcode.executar_script()
```

### 5. Testar
```bash
streamlit run app.py
```

---

## 🎉 **Pronto!**

Agora você sabe exatamente como adicionar novos scripts ao PythonTools. O processo é sempre o mesmo:

1. **Criar** → arquivo em `scripts/`
2. **Implementar** → função `executar_script()`
3. **Adicionar** → ao menu
4. **Rotear** → no app.py
5. **Testar** → funcionamento

**Dica Final:** Comece sempre com algo simples e vá expandindo gradualmente. Mantenha o padrão visual e funcional consistente com as outras ferramentas!
