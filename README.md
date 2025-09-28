# 🛠️ PythonTools

Uma coleção de scripts Python interativos desenvolvidos com Streamlit para demonstrar conceitos de programação e fornecer ferramentas úteis para o dia a dia.

## 📋 Sobre o Projeto

**PythonTools** é um projeto educacional e prático que combina aprendizado de programação Python com desenvolvimento de ferramentas úteis. Cada script é cuidadosamente documentado e possui uma interface web interativa criada com Streamlit.

### 🎯 Objetivos

- **Educacional**: Demonstrar conceitos de programação Python de forma prática
- **Funcional**: Fornecer ferramentas úteis com interfaces amigáveis
- **Modular**: Estrutura organizada que facilita a adição de novas ferramentas
- **Interativo**: Experiência de usuário rica e responsiva

## 🚀 Ferramentas Disponíveis

### 🎯 Saudação Personalizada
- **Funcionalidade**: Gera saudações personalizadas com diferentes estilos
- **Conceitos**: Entrada de dados, processamento de strings, validação
- **Nível**: Iniciante

### 🧮 Calculadora Simples
- **Funcionalidade**: Calculadora completa com operações básicas e avançadas
- **Conceitos**: Operações matemáticas, tratamento de erros, interface com abas
- **Nível**: Iniciante/Intermediário

### 🔐 Gerador de Senhas
- **Funcionalidade**: Gerador de senhas seguras com critérios personalizáveis
- **Conceitos**: Geração criptográfica, validação de segurança, análise de dados
- **Nível**: Intermediário

### 📝 Analisador de Texto
- **Funcionalidade**: Análise estatística completa de textos com métricas detalhadas
- **Conceitos**: Expressões regulares, análise estatística, processamento de texto
- **Nível**: Intermediário/Avançado

### 💼 Gerador de Currículo LinkedIn ⭐ **NOVO**
- **Funcionalidade**: Converte perfil LinkedIn (PDF) em currículo Markdown formatado
- **Conceitos**: Upload de arquivos, processamento de PDFs, análise de texto, geração de documentos
- **Nível**: Intermediário/Avançado

## 🔧 Tecnologias Utilizadas

- **Python 3.11**: Linguagem principal
- **Streamlit**: Framework para interfaces web
- **PDFplumber**: Processamento de documentos PDF
- **Bibliotecas padrão**: math, random, secrets, string, re, collections, datetime

## 📦 Instalação e Execução

### Pré-requisitos
- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone o repositório:**
```bash
git clone <url-do-repositorio>
cd PythonTools
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Execute a aplicação:**
```bash
streamlit run app.py
```

4. **Acesse no navegador:**
```
http://localhost:8501
```

## 📁 Estrutura do Projeto

```
PythonTools/
├── app.py                           # Aplicação principal
├── scripts/                         # Módulos das ferramentas
│   ├── saudacao.py                 # Script de saudação personalizada
│   ├── calculadora.py              # Script da calculadora
│   ├── gerador_senhas.py           # Script do gerador de senhas
│   ├── analisador_texto.py         # Script do analisador de texto
│   └── gerador_curriculo_linkedin.py # Script do gerador de currículo
├── .streamlit/                      # Configurações do Streamlit
│   └── config.toml                 # Tema e configurações
├── README.md                        # Documentação do projeto
├── requirements.txt                 # Dependências do projeto
├── .gitignore                      # Arquivos ignorados pelo Git
├── test_funcionalidades.py        # Testes automatizados
├── GUIA_IMPLEMENTACAO.md           # Guia de implementação
├── EXEMPLO_IMPLEMENTACAO_ZERO.md   # Exemplo prático do zero
├── COMO_ADICIONAR_SCRIPTS.md       # Como adicionar novos scripts
└── ADICIONAR_GERADOR_CURRICULO.md  # Guia específico do gerador de currículo
```

## 🎓 Conceitos Demonstrados

### Programação Básica
- Entrada e validação de dados
- Processamento de strings
- Operações matemáticas
- Estruturas condicionais

### Programação Intermediária
- Tratamento de exceções
- Modularização de código
- Estado da aplicação
- Interfaces com múltiplas abas
- Expressões regulares

### Programação Avançada
- Geração criptograficamente segura
- Análise de dados em tempo real
- Processamento de arquivos PDF
- Upload e download de arquivos
- Validação complexa
- Arquitetura modular

## 🆕 Novidades da Versão Atual

### ✨ Gerador de Currículo LinkedIn
- **Upload de PDFs**: Interface drag-and-drop para arquivos
- **Extração inteligente**: Processamento automático de texto
- **Formatação profissional**: Conversão para Markdown estruturado
- **Download direto**: Arquivo pronto para uso
- **Prévia em tempo real**: Visualização do resultado

### 🔧 Melhorias Técnicas
- **Nova dependência**: PDFplumber para processamento de PDFs
- **Interface aprimorada**: Cards reorganizados e informações atualizadas
- **Documentação expandida**: Guias específicos para cada ferramenta
- **Testes atualizados**: Validação de todas as funcionalidades

## 🗺️ Roadmap

### Próximas Ferramentas
- [ ] 📏 Conversor de Unidades
- [ ] 🔢 Contador de Caracteres
- [ ] 📊 Gerador de QR Code
- [ ] 📅 Calculadora de Datas
- [ ] 🆔 Validador de CPF/CNPJ
- [ ] 🔗 Encurtador de URLs

### Funcionalidades Planejadas
- [ ] Exportação de resultados
- [ ] Histórico persistente
- [ ] Temas personalizáveis
- [ ] API REST
- [ ] Modo offline
- [ ] Integração com APIs externas

### Melhorias Técnicas
- [x] Testes automatizados
- [ ] Deploy automatizado
- [ ] Monitoramento de performance
- [ ] Documentação API
- [ ] Containerização com Docker
- [ ] CI/CD Pipeline

## 🤝 Contribuição

Este projeto está aberto para contribuições! Sinta-se à vontade para:

1. **Reportar bugs** através das issues
2. **Sugerir novas ferramentas** ou funcionalidades
3. **Contribuir com código** através de pull requests
4. **Melhorar a documentação**

### Como Contribuir

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-ferramenta`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova ferramenta'`)
4. Push para a branch (`git push origin feature/nova-ferramenta`)
5. Abra um Pull Request

### Adicionando Novas Ferramentas

Consulte o arquivo `COMO_ADICIONAR_SCRIPTS.md` para um guia detalhado sobre como adicionar novas ferramentas ao PythonTools.

## 📊 Estatísticas do Projeto

- **🛠️ Ferramentas**: 5 ativas
- **📝 Linhas de código**: 1500+ (Python)
- **📁 Arquivos**: 15+ organizados
- **🧪 Testes**: 100% de aprovação
- **📚 Documentação**: Completa e atualizada

## 🧪 Testes

Execute os testes automatizados:

```bash
python test_funcionalidades.py
```

Resultado esperado:
```
🎉 TODOS OS TESTES PASSARAM! O PythonTools está funcionando perfeitamente!
```

## 📖 Documentação Adicional

- **GUIA_IMPLEMENTACAO.md**: Arquitetura e padrões do projeto
- **EXEMPLO_IMPLEMENTACAO_ZERO.md**: Como implementar do zero
- **COMO_ADICIONAR_SCRIPTS.md**: Guia para adicionar novas ferramentas
- **ADICIONAR_GERADOR_CURRICULO.md**: Integração do gerador de currículo

## 📝 Licença

Este projeto é desenvolvido para fins educacionais e está disponível sob a licença MIT.

## 👨‍💻 Autor

Desenvolvido como projeto de aprendizado em Python e desenvolvimento web.

## 🔗 Links Úteis

- **Streamlit**: https://streamlit.io/
- **Python**: https://python.org/
- **PDFplumber**: https://github.com/jsvine/pdfplumber

---

**💡 Dica**: Use o menu lateral na aplicação para navegar entre as diferentes ferramentas. Cada uma inclui documentação detalhada e exemplos práticos!

**🔄 Atualizações**: Este projeto está em desenvolvimento ativo. Novas ferramentas e funcionalidades são adicionadas regularmente.

**🤝 Contribuições**: Sua participação é bem-vinda! Contribua com código, sugestões ou feedback.
