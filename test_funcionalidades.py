#!/usr/bin/env python3.11
"""
Script de teste para validar todas as funcionalidades do PythonTools
"""

import sys
import os
import traceback

# Adicionar pasta scripts ao path
sys.path.append('scripts')

def testar_importacoes():
    """Testa se todos os módulos podem ser importados"""
    print("🔍 Testando importações...")
    
    try:
        import saudacao, calculadora, gerador_senhas, analisador_texto
        print("✅ Todas as importações bem-sucedidas")
        return True
    except ImportError as e:
        print(f"❌ Erro na importação: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def testar_funcao_saudacao():
    """Testa a função de processamento de saudação"""
    print("\n🎯 Testando função de saudação...")
    
    try:
        import saudacao
        resultado = saudacao.processar_saudacao("Teste", "Casual", True)
        
        if "Teste" in resultado and "🚀" in resultado:
            print("✅ Função de saudação funcionando corretamente")
            return True
        else:
            print(f"❌ Resultado inesperado: {resultado}")
            return False
            
    except Exception as e:
        print(f"❌ Erro na função de saudação: {e}")
        traceback.print_exc()
        return False

def testar_funcao_calculadora():
    """Testa as funções da calculadora"""
    print("\n🧮 Testando funções da calculadora...")
    
    try:
        import calculadora
        
        # Testar operação básica
        resultado = calculadora.realizar_operacao_basica(10, "+", 5)
        if resultado == 15:
            print("✅ Operação de soma funcionando")
        else:
            print(f"❌ Erro na soma: esperado 15, obtido {resultado}")
            return False
        
        # Testar divisão por zero
        try:
            calculadora.realizar_operacao_basica(10, "÷", 0)
            print("❌ Divisão por zero deveria gerar erro")
            return False
        except ValueError:
            print("✅ Tratamento de divisão por zero funcionando")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro nas funções da calculadora: {e}")
        traceback.print_exc()
        return False

def testar_funcao_gerador_senhas():
    """Testa as funções do gerador de senhas"""
    print("\n🔐 Testando funções do gerador de senhas...")
    
    try:
        import gerador_senhas
        
        # Testar geração de senha
        senha = gerador_senhas.gerar_senha_segura(12, True, True, True, True)
        
        if len(senha) == 12:
            print("✅ Geração de senha com comprimento correto")
        else:
            print(f"❌ Comprimento incorreto: esperado 12, obtido {len(senha)}")
            return False
        
        # Testar avaliação de força
        forca = gerador_senhas.avaliar_forca_senha("Abc123!@#")
        if forca in ["Fraca", "Média", "Forte", "Muito Forte"]:
            print("✅ Avaliação de força funcionando")
        else:
            print(f"❌ Avaliação de força inválida: {forca}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erro nas funções do gerador de senhas: {e}")
        traceback.print_exc()
        return False

def testar_funcao_analisador_texto():
    """Testa as funções do analisador de texto"""
    print("\n📝 Testando funções do analisador de texto...")
    
    try:
        import analisador_texto
        
        texto_teste = "Este é um texto de teste. Ele tem duas frases!"
        resultado = analisador_texto.analisar_texto(texto_teste)
        
        # Verificar estrutura do resultado
        if 'estatisticas_basicas' in resultado:
            print("✅ Estrutura de resultado correta")
        else:
            print("❌ Estrutura de resultado incorreta")
            return False
        
        # Verificar contagem de palavras
        palavras_esperadas = len(texto_teste.split())
        palavras_obtidas = resultado['estatisticas_basicas']['palavras']
        
        if palavras_obtidas == palavras_esperadas:
            print("✅ Contagem de palavras correta")
        else:
            print(f"❌ Contagem incorreta: esperado {palavras_esperadas}, obtido {palavras_obtidas}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erro nas funções do analisador de texto: {e}")
        traceback.print_exc()
        return False

def testar_estrutura_arquivos():
    """Testa se todos os arquivos necessários existem"""
    print("\n📁 Testando estrutura de arquivos...")
    
    arquivos_necessarios = [
        'app.py',
        'README.md',
        'requirements.txt',
        '.gitignore',
        'scripts/saudacao.py',
        'scripts/calculadora.py',
        'scripts/gerador_senhas.py',
        'scripts/analisador_texto.py'
    ]
    
    todos_existem = True
    
    for arquivo in arquivos_necessarios:
        if os.path.exists(arquivo):
            print(f"✅ {arquivo}")
        else:
            print(f"❌ {arquivo} - AUSENTE")
            todos_existem = False
    
    return todos_existem

def executar_todos_testes():
    """Executa todos os testes e gera relatório"""
    print("🧪 INICIANDO TESTES DO PYTHONTOOLS")
    print("=" * 50)
    
    testes = [
        ("Estrutura de Arquivos", testar_estrutura_arquivos),
        ("Importações", testar_importacoes),
        ("Saudação", testar_funcao_saudacao),
        ("Calculadora", testar_funcao_calculadora),
        ("Gerador de Senhas", testar_funcao_gerador_senhas),
        ("Analisador de Texto", testar_funcao_analisador_texto)
    ]
    
    resultados = []
    
    for nome, funcao_teste in testes:
        try:
            resultado = funcao_teste()
            resultados.append((nome, resultado))
        except Exception as e:
            print(f"❌ Erro crítico no teste {nome}: {e}")
            resultados.append((nome, False))
    
    # Relatório final
    print("\n" + "=" * 50)
    print("📊 RELATÓRIO FINAL DOS TESTES")
    print("=" * 50)
    
    sucessos = 0
    total = len(resultados)
    
    for nome, resultado in resultados:
        status = "✅ PASSOU" if resultado else "❌ FALHOU"
        print(f"{nome:20} | {status}")
        if resultado:
            sucessos += 1
    
    print("-" * 50)
    print(f"TOTAL: {sucessos}/{total} testes passaram ({sucessos/total*100:.1f}%)")
    
    if sucessos == total:
        print("🎉 TODOS OS TESTES PASSARAM! O PythonTools está funcionando perfeitamente!")
        return True
    else:
        print("⚠️  Alguns testes falharam. Verifique os erros acima.")
        return False

if __name__ == "__main__":
    executar_todos_testes()
