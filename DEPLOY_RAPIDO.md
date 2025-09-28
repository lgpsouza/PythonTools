# 🚀 Deploy Rápido - Streamlit Cloud

Guia super rápido para publicar seu PythonTools em **5 minutos**!

## ⚡ Passo a Passo Rápido

### **1. Preparar Repositório GitHub (2 min)**

```bash
# Se ainda não tem repositório
git init
git add .
git commit -m "PythonTools - Primeira versão"

# Criar repositório no GitHub (via web)
# Depois conectar:
git remote add origin https://github.com/SEU-USUARIO/PythonTools.git
git push -u origin main
```

### **2. Deploy no Streamlit Cloud (2 min)**

1. **Acesse:** https://share.streamlit.io/
2. **Login** com sua conta GitHub
3. **Clique:** "New app"
4. **Configure:**
   - Repository: `SEU-USUARIO/PythonTools`
   - Branch: `main`
   - Main file path: `app.py`
5. **Clique:** "Deploy!"

### **3. Aguardar (1 min)**

- ⏱️ Deploy automático em 1-2 minutos
- 📱 Você receberá a URL: `https://pythontools-xxx.streamlit.app`
- ✅ Pronto! Seu site está no ar!

## 🎯 URL Final

Seu PythonTools estará disponível em:
```
https://pythontools-[hash].streamlit.app
```

## 🔄 Atualizações Automáticas

- Qualquer `git push` atualiza o site automaticamente
- Sem necessidade de redeploy manual
- Logs disponíveis na interface do Streamlit Cloud

## ✅ Verificação

Teste se está funcionando:
- [ ] Site carrega
- [ ] Menu lateral funciona
- [ ] Todas as 5 ferramentas carregam
- [ ] Upload de PDF funciona (Gerador de Currículo)

## 🚨 Se Algo Der Errado

### Erro comum: "Requirements not found"
**Solução:** Verificar se `requirements.txt` está na raiz

### Erro: "Module not found"
**Solução:** Verificar se pasta `scripts/` está no repositório

### Site não carrega
**Solução:** Verificar logs no Streamlit Cloud

## 🎉 Pronto!

Em menos de 5 minutos seu PythonTools está online e acessível para qualquer pessoa no mundo!

**Compartilhe a URL com amigos e colegas!** 🌐
