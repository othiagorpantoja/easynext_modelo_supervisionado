"""
Exemplo de Aprendizado Supervisionado com Dataset Iris
=====================================================

Este script demonstra os conceitos fundamentais do Aprendizado Supervisionado:
- Carregamento e exploração de dados com rótulos
- Divisão dos dados em treino e teste
- Treinamento de um modelo de Árvore de Decisão
- Avaliação da performance do modelo
- Visualização dos resultados

Autor: EasyNext Informática
Data: 2024
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Usa backend não-interativo
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Configuração para exibir gráficos em português
plt.rcParams['font.size'] = 10
plt.rcParams['figure.figsize'] = (12, 8)

class ModeloSupervisionadoIris:
    """
    Classe que implementa um modelo de Aprendizado Supervisionado
    para classificação das espécies do dataset Iris.
    """
    
    def __init__(self):
        """Inicializa o modelo e carrega os dados."""
        self.dados = None
        self.rotulos = None
        self.nomes_caracteristicas = None
        self.nomes_classes = None
        self.modelo = None
        self.X_treino = None
        self.X_teste = None
        self.y_treino = None
        self.y_teste = None
        
    def carregar_dados(self):
        """
        Carrega o dataset Iris do scikit-learn.
        
        O dataset Iris contém:
        - 150 amostras de flores
        - 4 características: comprimento e largura da sépala e pétala
        - 3 classes: Setosa, Versicolour, Virginica
        """
        print("🌺 Carregando dataset Iris...")
        
        # Carrega o dataset
        iris = load_iris()
        
        # Extrai os dados e rótulos
        self.dados = iris.data
        self.rotulos = iris.target
        self.nomes_caracteristicas = iris.feature_names
        self.nomes_classes = iris.target_names
        
        print(f"✅ Dataset carregado com sucesso!")
        print(f"   📊 Forma dos dados: {self.dados.shape}")
        print(f"   🏷️  Classes disponíveis: {list(self.nomes_classes)}")
        print(f"   📏 Características: {list(self.nomes_caracteristicas)}")
        
        return self
    
    def explorar_dados(self):
        """
        Explora e visualiza os dados do dataset Iris.
        """
        print("\n🔍 Explorando os dados...")
        
        # Cria DataFrame para facilitar a análise
        df = pd.DataFrame(self.dados, columns=self.nomes_caracteristicas)
        df['especie'] = [self.nomes_classes[i] for i in self.rotulos]
        
        # Estatísticas descritivas
        print("\n📈 Estatísticas descritivas:")
        print(df.describe())
        
        # Contagem por classe
        print("\n📊 Distribuição das classes:")
        contagem = df['especie'].value_counts()
        for especie, count in contagem.items():
            print(f"   {especie}: {count} amostras")
        
        # Visualizações
        self._criar_visualizacoes(df)
        
        return self
    
    def _criar_visualizacoes(self, df):
        """
        Cria visualizações dos dados.
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Análise Exploratória do Dataset Iris', fontsize=16, fontweight='bold')
        
        # 1. Distribuição das classes
        axes[0, 0].pie(df['especie'].value_counts(), 
                      labels=df['especie'].value_counts().index,
                      autopct='%1.1f%%',
                      colors=['#ff9999', '#66b3ff', '#99ff99'])
        axes[0, 0].set_title('Distribuição das Espécies')
        
        # 2. Boxplot das características
        df_melted = df.melt(id_vars=['especie'], 
                           value_vars=self.nomes_caracteristicas,
                           var_name='caracteristica', 
                           value_name='valor')
        
        sns.boxplot(data=df_melted, x='caracteristica', y='valor', hue='especie', ax=axes[0, 1])
        axes[0, 1].set_title('Distribuição das Características por Espécie')
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # 3. Scatter plot: comprimento vs largura da pétala
        for especie in df['especie'].unique():
            dados_especie = df[df['especie'] == especie]
            axes[1, 0].scatter(dados_especie['petal length (cm)'], 
                             dados_especie['petal width (cm)'],
                             label=especie, alpha=0.7, s=60)
        
        axes[1, 0].set_xlabel('Comprimento da Pétala (cm)')
        axes[1, 0].set_ylabel('Largura da Pétala (cm)')
        axes[1, 0].set_title('Comprimento vs Largura da Pétala')
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Matriz de correlação
        corr_matrix = df[self.nomes_caracteristicas].corr()
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, ax=axes[1, 1])
        axes[1, 1].set_title('Matriz de Correlação das Características')
        
        plt.tight_layout()
        plt.savefig('analise_exploratoria_iris.png', dpi=300, bbox_inches='tight')
        plt.close()  # Fecha a figura para liberar memória
        print("   📊 Gráfico salvo: analise_exploratoria_iris.png")
    
    def dividir_dados(self, tamanho_teste=0.2, random_state=42):
        """
        Divide os dados em conjuntos de treino e teste.
        
        Args:
            tamanho_teste (float): Proporção dos dados para teste (padrão: 0.2 = 20%)
            random_state (int): Semente para reprodutibilidade
        """
        print(f"\n✂️  Dividindo os dados em treino e teste...")
        print(f"   📊 Tamanho do teste: {tamanho_teste*100:.0f}%")
        
        # Divide os dados
        self.X_treino, self.X_teste, self.y_treino, self.y_teste = train_test_split(
            self.dados, self.rotulos, 
            test_size=tamanho_teste, 
            random_state=random_state,
            stratify=self.rotulos  # Mantém a proporção das classes
        )
        
        print(f"   ✅ Divisão concluída!")
        print(f"   🎯 Dados de treino: {self.X_treino.shape[0]} amostras")
        print(f"   🧪 Dados de teste: {self.X_teste.shape[0]} amostras")
        
        return self
    
    def treinar_modelo(self, max_depth=3, random_state=42):
        """
        Treina um modelo de Árvore de Decisão.
        
        Args:
            max_depth (int): Profundidade máxima da árvore
            random_state (int): Semente para reprodutibilidade
        """
        print(f"\n🌳 Treinando modelo de Árvore de Decisão...")
        print(f"   📏 Profundidade máxima: {max_depth}")
        
        # Cria e treina o modelo
        self.modelo = DecisionTreeClassifier(
            max_depth=max_depth,
            random_state=random_state
        )
        
        # Treina o modelo com os dados de treino
        self.modelo.fit(self.X_treino, self.y_treino)
        
        print(f"   ✅ Modelo treinado com sucesso!")
        
        # Mostra a importância das características
        importancia = self.modelo.feature_importances_
        print(f"\n📊 Importância das características:")
        for i, (caracteristica, imp) in enumerate(zip(self.nomes_caracteristicas, importancia)):
            print(f"   {caracteristica}: {imp:.3f}")
        
        return self
    
    def visualizar_arvore(self):
        """
        Visualiza a árvore de decisão treinada.
        """
        print(f"\n🌳 Visualizando a Árvore de Decisão...")
        
        plt.figure(figsize=(20, 12))
        plot_tree(self.modelo, 
                 feature_names=self.nomes_caracteristicas,
                 class_names=self.nomes_classes,
                 filled=True,
                 rounded=True,
                 fontsize=10)
        
        plt.title('Árvore de Decisão para Classificação das Espécies Iris', 
                 fontsize=16, fontweight='bold', pad=20)
        plt.savefig('arvore_decisao_iris.png', dpi=300, bbox_inches='tight')
        plt.close()  # Fecha a figura para liberar memória
        print("   🌳 Árvore salva: arvore_decisao_iris.png")
        
        return self
    
    def avaliar_modelo(self):
        """
        Avalia a performance do modelo nos dados de teste.
        """
        print(f"\n📊 Avaliando a performance do modelo...")
        
        # Faz previsões
        previsoes = self.modelo.predict(self.X_teste)
        
        # Calcula a acurácia
        acuracia = accuracy_score(self.y_teste, previsoes)
        
        print(f"   🎯 Acurácia: {acuracia:.3f} ({acuracia*100:.1f}%)")
        
        # Relatório detalhado
        print(f"\n📋 Relatório de Classificação:")
        print(classification_report(self.y_teste, previsoes, 
                                  target_names=self.nomes_classes))
        
        # Matriz de confusão
        self._plotar_matriz_confusao(self.y_teste, previsoes)
        
        return acuracia
    
    def _plotar_matriz_confusao(self, y_real, y_pred):
        """
        Plota a matriz de confusão.
        """
        cm = confusion_matrix(y_real, y_pred)
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                   xticklabels=self.nomes_classes,
                   yticklabels=self.nomes_classes)
        
        plt.title('Matriz de Confusão', fontsize=14, fontweight='bold')
        plt.xlabel('Previsões do Modelo')
        plt.ylabel('Valores Reais')
        plt.tight_layout()
        plt.savefig('matriz_confusao_iris.png', dpi=300, bbox_inches='tight')
        plt.close()  # Fecha a figura para liberar memória
        print("   📋 Matriz de confusão salva: matriz_confusao_iris.png")
    
    def fazer_previsao(self, comprimento_sepala, largura_sepala, 
                      comprimento_petala, largura_petala):
        """
        Faz uma previsão para uma nova amostra.
        
        Args:
            comprimento_sepala (float): Comprimento da sépala em cm
            largura_sepala (float): Largura da sépala em cm
            comprimento_petala (float): Comprimento da pétala em cm
            largura_petala (float): Largura da pétala em cm
        """
        if self.modelo is None:
            print("❌ Modelo não foi treinado ainda!")
            return None
        
        # Prepara os dados
        nova_amostra = np.array([[comprimento_sepala, largura_sepala, 
                                comprimento_petala, largura_petala]])
        
        # Faz a previsão
        previsao = self.modelo.predict(nova_amostra)[0]
        probabilidades = self.modelo.predict_proba(nova_amostra)[0]
        
        especie_prevista = self.nomes_classes[previsao]
        
        print(f"\n🔮 Previsão para nova amostra:")
        print(f"   📏 Características: {comprimento_sepala:.1f}, {largura_sepala:.1f}, {comprimento_petala:.1f}, {largura_petala:.1f}")
        print(f"   🌺 Espécie prevista: {especie_prevista}")
        print(f"   📊 Probabilidades:")
        
        for i, (especie, prob) in enumerate(zip(self.nomes_classes, probabilidades)):
            print(f"      {especie}: {prob:.3f} ({prob*100:.1f}%)")
        
        return especie_prevista, probabilidades

def main():
    """
    Função principal que executa o exemplo completo.
    """
    print("=" * 60)
    print("🌺 EXEMPLO DE APRENDIZADO SUPERVISIONADO - DATASET IRIS")
    print("=" * 60)
    
    # Cria e executa o modelo
    modelo = ModeloSupervisionadoIris()
    
    # Executa o pipeline completo
    modelo.carregar_dados() \
          .explorar_dados() \
          .dividir_dados() \
          .treinar_modelo() \
          .visualizar_arvore() \
          .avaliar_modelo()
    
    # Exemplo de previsão
    print("\n" + "=" * 60)
    print("🔮 EXEMPLO DE PREVISÃO")
    print("=" * 60)
    
    # Faz previsões para algumas amostras de exemplo
    exemplos = [
        (5.1, 3.5, 1.4, 0.2),  # Setosa
        (6.2, 2.9, 4.3, 1.3),  # Versicolour
        (7.2, 3.0, 5.8, 1.6)   # Virginica
    ]
    
    for i, (sep_len, sep_wid, pet_len, pet_wid) in enumerate(exemplos, 1):
        print(f"\n--- Exemplo {i} ---")
        modelo.fazer_previsao(sep_len, sep_wid, pet_len, pet_wid)
    
    print("\n" + "=" * 60)
    print("✅ EXEMPLO CONCLUÍDO COM SUCESSO!")
    print("=" * 60)
    print("\n📁 Arquivos gerados:")
    print("   📊 analise_exploratoria_iris.png")
    print("   🌳 arvore_decisao_iris.png")
    print("   📋 matriz_confusao_iris.png")

if __name__ == "__main__":
    main()
