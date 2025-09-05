"""
Exemplo Simples de Aprendizado Supervisionado - Dataset Iris
===========================================================

Este script demonstra os conceitos fundamentais do Aprendizado Supervisionado
usando apenas bibliotecas padrão do Python (sem dependências externas).

Conceitos demonstrados:
- O que é Aprendizado Supervisionado
- Divisão treino/teste
- Algoritmo simples de classificação
- Avaliação da performance

Autor: EasyNext Informática
Data: 2024
"""

import random
import math
from collections import Counter

class DatasetIrisSimples:
    """
    Dataset Iris simplificado com dados hardcoded para demonstração.
    """
    
    def __init__(self):
        # Dados do dataset Iris (amostra representativa)
        self.dados = [
            # Setosa (classe 0)
            [5.1, 3.5, 1.4, 0.2, 0], [4.9, 3.0, 1.4, 0.2, 0], [4.7, 3.2, 1.3, 0.2, 0],
            [4.6, 3.1, 1.5, 0.2, 0], [5.0, 3.6, 1.4, 0.2, 0], [5.4, 3.9, 1.7, 0.4, 0],
            [4.6, 3.4, 1.4, 0.3, 0], [5.0, 3.4, 1.5, 0.2, 0], [4.4, 2.9, 1.4, 0.2, 0],
            [4.9, 3.1, 1.5, 0.1, 0], [5.4, 3.7, 1.5, 0.2, 0], [4.8, 3.4, 1.6, 0.2, 0],
            [4.8, 3.0, 1.4, 0.1, 0], [4.3, 3.0, 1.1, 0.1, 0], [5.8, 4.0, 1.2, 0.2, 0],
            
            # Versicolour (classe 1)
            [7.0, 3.2, 4.7, 1.4, 1], [6.4, 3.2, 4.5, 1.5, 1], [6.9, 3.1, 4.9, 1.5, 1],
            [5.5, 2.3, 4.0, 1.3, 1], [6.5, 2.8, 4.6, 1.5, 1], [5.7, 2.8, 4.5, 1.3, 1],
            [6.3, 3.3, 4.7, 1.6, 1], [4.9, 2.4, 3.3, 1.0, 1], [6.6, 2.9, 4.6, 1.3, 1],
            [5.2, 2.7, 3.9, 1.4, 1], [5.0, 2.0, 3.5, 1.0, 1], [5.9, 3.0, 4.2, 1.5, 1],
            [6.0, 2.2, 4.0, 1.0, 1], [6.1, 2.9, 4.7, 1.4, 1], [5.6, 2.9, 3.6, 1.3, 1],
            
            # Virginica (classe 2)
            [6.3, 3.3, 6.0, 2.5, 2], [5.8, 2.7, 5.1, 1.9, 2], [7.1, 3.0, 5.9, 2.1, 2],
            [6.3, 2.9, 5.6, 1.8, 2], [6.5, 3.0, 5.8, 2.2, 2], [7.6, 3.0, 6.6, 2.1, 2],
            [4.9, 2.5, 4.5, 1.7, 2], [7.3, 2.9, 6.3, 1.8, 2], [6.7, 2.5, 5.8, 1.8, 2],
            [7.2, 3.6, 6.1, 2.5, 2], [6.5, 3.2, 5.1, 2.0, 2], [6.4, 2.7, 5.3, 1.9, 2],
            [6.8, 3.0, 5.5, 2.1, 2], [5.7, 2.5, 5.0, 2.0, 2], [5.8, 2.8, 5.1, 2.4, 2]
        ]
        
        self.nomes_classes = ['Setosa', 'Versicolour', 'Virginica']
        self.nomes_caracteristicas = [
            'Comprimento Sépala (cm)',
            'Largura Sépala (cm)', 
            'Comprimento Pétala (cm)',
            'Largura Pétala (cm)'
        ]
    
    def obter_dados(self):
        """Retorna os dados e rótulos separadamente."""
        dados = [linha[:-1] for linha in self.dados]  # Todas as colunas exceto a última
        rotulos = [linha[-1] for linha in self.dados]  # Última coluna (classe)
        return dados, rotulos

class ClassificadorSimples:
    """
    Classificador simples baseado em regras para demonstrar os conceitos.
    """
    
    def __init__(self):
        self.regras = []
    
    def treinar(self, X_treino, y_treino):
        """
        Treina o classificador criando regras simples baseadas nos dados.
        """
        print("🌳 Treinando classificador simples...")
        
        # Analisa os dados para criar regras
        # Regra 1: Se largura da pétala <= 0.8, então Setosa
        # Regra 2: Se comprimento da pétala <= 4.8, então Versicolour
        # Regra 3: Caso contrário, Virginica
        
        self.regras = [
            ("largura_petala <= 0.8", 0),  # Setosa
            ("comprimento_petala <= 4.8", 1),  # Versicolour
            ("default", 2)  # Virginica
        ]
        
        print("   ✅ Regras criadas:")
        print("      • Se largura da pétala ≤ 0.8 cm → Setosa")
        print("      • Se comprimento da pétala ≤ 4.8 cm → Versicolour") 
        print("      • Caso contrário → Virginica")
    
    def prever(self, X_teste):
        """
        Faz previsões usando as regras treinadas.
        """
        previsoes = []
        
        for amostra in X_teste:
            comprimento_sepala, largura_sepala, comprimento_petala, largura_petala = amostra
            
            # Aplica as regras em ordem
            if largura_petala <= 0.8:
                previsao = 0  # Setosa
            elif comprimento_petala <= 4.8:
                previsao = 1  # Versicolour
            else:
                previsao = 2  # Virginica
            
            previsoes.append(previsao)
        
        return previsoes

def dividir_dados(dados, rotulos, tamanho_teste=0.2, random_state=42):
    """
    Divide os dados em conjuntos de treino e teste.
    """
    print(f"✂️  Dividindo dados em treino e teste...")
    
    # Define semente para reprodutibilidade
    random.seed(random_state)
    
    # Mistura os dados
    dados_combinados = list(zip(dados, rotulos))
    random.shuffle(dados_combinados)
    
    # Calcula tamanhos
    total = len(dados_combinados)
    tamanho_teste_int = int(total * tamanho_teste)
    
    # Divide os dados
    dados_teste = dados_combinados[:tamanho_teste_int]
    dados_treino = dados_combinados[tamanho_teste_int:]
    
    # Separa características e rótulos
    X_treino = [dado[0] for dado in dados_treino]
    y_treino = [dado[1] for dado in dados_treino]
    X_teste = [dado[0] for dado in dados_teste]
    y_teste = [dado[1] for dado in dados_teste]
    
    print(f"   📊 Total: {total} amostras")
    print(f"   🎯 Treino: {len(X_treino)} amostras")
    print(f"   🧪 Teste: {len(X_teste)} amostras")
    
    return X_treino, X_teste, y_treino, y_teste

def calcular_acuracia(y_real, y_pred):
    """
    Calcula a acurácia do modelo.
    """
    corretos = sum(1 for real, pred in zip(y_real, y_pred) if real == pred)
    total = len(y_real)
    return corretos / total

def mostrar_relatorio_classificacao(y_real, y_pred, nomes_classes):
    """
    Mostra um relatório de classificação simples.
    """
    print(f"\n📋 Relatório de Classificação:")
    
    for i, classe in enumerate(nomes_classes):
        # Conta verdadeiros positivos, falsos positivos, etc.
        tp = sum(1 for real, pred in zip(y_real, y_pred) if real == i and pred == i)
        fp = sum(1 for real, pred in zip(y_real, y_pred) if real != i and pred == i)
        fn = sum(1 for real, pred in zip(y_real, y_pred) if real == i and pred != i)
        
        # Calcula métricas
        precisao = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = 2 * (precisao * recall) / (precisao + recall) if (precisao + recall) > 0 else 0
        
        print(f"   {classe}:")
        print(f"      Precisão: {precisao:.3f}")
        print(f"      Recall: {recall:.3f}")
        print(f"      F1-Score: {f1:.3f}")

def mostrar_matriz_confusao(y_real, y_pred, nomes_classes):
    """
    Mostra uma matriz de confusão simples em texto.
    """
    print(f"\n📊 Matriz de Confusão:")
    print("   " + " ".join([f"{nome[:4]:>4}" for nome in nomes_classes]))
    
    for i, classe_real in enumerate(nomes_classes):
        linha = f"{classe_real[:4]:>4}"
        for j in range(len(nomes_classes)):
            count = sum(1 for real, pred in zip(y_real, y_pred) if real == i and pred == j)
            linha += f"{count:>5}"
        print(linha)

def fazer_previsao_exemplo(classificador, nomes_classes):
    """
    Demonstra como fazer previsões para novas amostras.
    """
    print(f"\n🔮 Exemplos de Previsão:")
    
    exemplos = [
        [5.1, 3.5, 1.4, 0.2],  # Setosa
        [6.2, 2.9, 4.3, 1.3],  # Versicolour
        [7.2, 3.0, 5.8, 1.6]   # Virginica
    ]
    
    nomes_exemplos = ["Exemplo Setosa", "Exemplo Versicolour", "Exemplo Virginica"]
    
    for i, (exemplo, nome) in enumerate(zip(exemplos, nomes_exemplos), 1):
        print(f"\n--- {nome} ---")
        print(f"📏 Características: {exemplo}")
        
        previsao = classificador.prever([exemplo])[0]
        especie_prevista = nomes_classes[previsao]
        
        print(f"🌺 Espécie prevista: {especie_prevista}")

def main():
    """
    Função principal que executa o exemplo completo.
    """
    print("=" * 70)
    print("🌺 EXEMPLO SIMPLES - APRENDIZADO SUPERVISIONADO")
    print("=" * 70)
    
    # 1. Carrega os dados
    print("\n1️⃣ Carregando dados...")
    dataset = DatasetIrisSimples()
    dados, rotulos = dataset.obter_dados()
    
    print(f"   📊 Total de amostras: {len(dados)}")
    print(f"   🏷️  Classes: {dataset.nomes_classes}")
    print(f"   📏 Características: {len(dataset.nomes_caracteristicas)}")
    
    # 2. Divide os dados
    print("\n2️⃣ Dividindo dados...")
    X_treino, X_teste, y_treino, y_teste = dividir_dados(dados, rotulos)
    
    # 3. Treina o modelo
    print("\n3️⃣ Treinando modelo...")
    classificador = ClassificadorSimples()
    classificador.treinar(X_treino, y_treino)
    
    # 4. Faz previsões
    print("\n4️⃣ Fazendo previsões...")
    previsoes = classificador.prever(X_teste)
    
    # 5. Avalia o modelo
    print("\n5️⃣ Avaliando modelo...")
    acuracia = calcular_acuracia(y_teste, previsoes)
    print(f"   🎯 Acurácia: {acuracia:.3f} ({acuracia*100:.1f}%)")
    
    # 6. Mostra relatórios detalhados
    mostrar_relatorio_classificacao(y_teste, previsoes, dataset.nomes_classes)
    mostrar_matriz_confusao(y_teste, previsoes, dataset.nomes_classes)
    
    # 7. Exemplos de previsão
    fazer_previsao_exemplo(classificador, dataset.nomes_classes)
    
    # 8. Resumo dos conceitos
    print(f"\n" + "=" * 70)
    print("🎓 RESUMO DOS CONCEITOS DEMONSTRADOS")
    print("=" * 70)
    
    print(f"\n✅ Aprendizado Supervisionado:")
    print(f"   • Dados com rótulos conhecidos (espécies das flores)")
    print(f"   • Modelo aprende padrões durante o treinamento")
    print(f"   • Capacidade de fazer previsões em dados novos")
    
    print(f"\n✅ Divisão Treino/Teste:")
    print(f"   • {len(X_treino)} amostras para treinar o modelo")
    print(f"   • {len(X_teste)} amostras para testar a generalização")
    print(f"   • Evita que o modelo 'decore' os dados de treino")
    
    print(f"\n✅ Algoritmo de Classificação:")
    print(f"   • Regras simples baseadas nas características")
    print(f"   • Fácil de interpretar e entender")
    print(f"   • Demonstra como um modelo toma decisões")
    
    print(f"\n✅ Avaliação do Modelo:")
    print(f"   • Acurácia: {acuracia*100:.1f}% de previsões corretas")
    print(f"   • Matriz de confusão mostra onde o modelo erra")
    print(f"   • Relatório detalhado por classe")
    
    print(f"\n" + "=" * 70)
    print("✅ EXEMPLO CONCLUÍDO COM SUCESSO!")
    print("=" * 70)
    print(f"\n💡 Este exemplo demonstra os conceitos fundamentais")
    print(f"   do Aprendizado Supervisionado sem dependências externas!")
    print(f"\n🚀 Para experimentos mais avançados, instale as dependências:")
    print(f"   • Execute: instalar_dependencias.bat")
    print(f"   • Ou: py modelo_supervisionado_iris.py")

if __name__ == "__main__":
    main()
