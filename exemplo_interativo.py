"""
Exemplo Interativo de Aprendizado Supervisionado
===============================================

Este script oferece uma versão mais interativa do exemplo,
permitindo que o usuário experimente diferentes parâmetros
e veja como eles afetam o modelo.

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
from sklearn.metrics import accuracy_score, classification_report
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
import warnings
warnings.filterwarnings('ignore')

class ExperimentoInterativo:
    """
    Classe para experimentos interativos com diferentes algoritmos
    e parâmetros no dataset Iris.
    """
    
    def __init__(self):
        """Inicializa o experimento."""
        self.dados = None
        self.rotulos = None
        self.nomes_caracteristicas = None
        self.nomes_classes = None
        self.X_treino = None
        self.X_teste = None
        self.y_treino = None
        self.y_teste = None
        self.resultados = {}
        
    def carregar_dados(self):
        """Carrega o dataset Iris."""
        iris = load_iris()
        self.dados = iris.data
        self.rotulos = iris.target
        self.nomes_caracteristicas = iris.feature_names
        self.nomes_classes = iris.target_names
        
        print("🌺 Dataset Iris carregado com sucesso!")
        return self
    
    def dividir_dados(self, tamanho_teste=0.2, random_state=42):
        """Divide os dados em treino e teste."""
        self.X_treino, self.X_teste, self.y_treino, self.y_teste = train_test_split(
            self.dados, self.rotulos, 
            test_size=tamanho_teste, 
            random_state=random_state,
            stratify=self.rotulos
        )
        print(f"✅ Dados divididos: {self.X_treino.shape[0]} treino, {self.X_teste.shape[0]} teste")
        return self
    
    def experimentar_algoritmos(self):
        """
        Testa diferentes algoritmos de classificação.
        """
        print("\n🔬 Testando diferentes algoritmos...")
        
        algoritmos = {
            'Árvore de Decisão': DecisionTreeClassifier(max_depth=3, random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'SVM': SVC(kernel='rbf', random_state=42),
            'K-NN': KNeighborsClassifier(n_neighbors=3)
        }
        
        for nome, algoritmo in algoritmos.items():
            # Treina o modelo
            algoritmo.fit(self.X_treino, self.y_treino)
            
            # Faz previsões
            previsoes = algoritmo.predict(self.X_teste)
            
            # Calcula acurácia
            acuracia = accuracy_score(self.y_teste, previsoes)
            
            self.resultados[nome] = {
                'modelo': algoritmo,
                'acuracia': acuracia,
                'previsoes': previsoes
            }
            
            print(f"   {nome}: {acuracia:.3f} ({acuracia*100:.1f}%)")
        
        return self
    
    def comparar_algoritmos(self):
        """
        Cria visualização comparando os algoritmos.
        """
        if not self.resultados:
            print("❌ Execute experimentar_algoritmos() primeiro!")
            return
        
        # Prepara dados para o gráfico
        nomes = list(self.resultados.keys())
        acuracias = [self.resultados[nome]['acuracia'] for nome in nomes]
        
        # Cria o gráfico
        plt.figure(figsize=(12, 6))
        
        # Gráfico de barras
        plt.subplot(1, 2, 1)
        cores = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
        barras = plt.bar(nomes, acuracias, color=cores)
        plt.title('Comparação de Algoritmos', fontsize=14, fontweight='bold')
        plt.ylabel('Acurácia')
        plt.ylim(0, 1)
        
        # Adiciona valores nas barras
        for barra, acuracia in zip(barras, acuracias):
            plt.text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.01,
                    f'{acuracia:.3f}', ha='center', va='bottom', fontweight='bold')
        
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        
        # Gráfico de pizza das acurácias
        plt.subplot(1, 2, 2)
        plt.pie(acuracias, labels=nomes, autopct='%1.1f%%', colors=cores)
        plt.title('Distribuição das Acurácias', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('comparacao_algoritmos.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   📊 Gráfico salvo: comparacao_algoritmos.png")
        
        return self
    
    def experimentar_profundidade_arvore(self, profundidades=[1, 2, 3, 4, 5, 10, None]):
        """
        Testa diferentes profundidades para a Árvore de Decisão.
        """
        print(f"\n🌳 Testando diferentes profundidades da árvore...")
        
        acuracias = []
        
        for profundidade in profundidades:
            # Cria modelo com profundidade específica
            modelo = DecisionTreeClassifier(max_depth=profundidade, random_state=42)
            modelo.fit(self.X_treino, self.y_treino)
            
            # Avalia
            previsoes = modelo.predict(self.X_teste)
            acuracia = accuracy_score(self.y_teste, previsoes)
            acuracias.append(acuracia)
            
            nome_prof = "Sem limite" if profundidade is None else str(profundidade)
            print(f"   Profundidade {nome_prof}: {acuracia:.3f} ({acuracia*100:.1f}%)")
        
        # Visualiza os resultados
        plt.figure(figsize=(10, 6))
        nomes_prof = ["Sem limite" if p is None else str(p) for p in profundidades]
        
        plt.plot(nomes_prof, acuracias, marker='o', linewidth=2, markersize=8)
        plt.title('Acurácia vs Profundidade da Árvore', fontsize=14, fontweight='bold')
        plt.xlabel('Profundidade Máxima')
        plt.ylabel('Acurácia')
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        
        # Destaca o melhor resultado
        melhor_idx = np.argmax(acuracias)
        plt.annotate(f'Melhor: {acuracias[melhor_idx]:.3f}',
                    xy=(melhor_idx, acuracias[melhor_idx]),
                    xytext=(melhor_idx, acuracias[melhor_idx] + 0.02),
                    ha='center', fontweight='bold',
                    arrowprops=dict(arrowstyle='->', color='red'))
        
        plt.tight_layout()
        plt.savefig('profundidade_vs_acuracia.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   🌳 Gráfico salvo: profundidade_vs_acuracia.png")
        
        return self
    
    def experimentar_tamanho_teste(self, tamanhos_teste=[0.1, 0.2, 0.3, 0.4, 0.5]):
        """
        Testa diferentes proporções de dados para teste.
        """
        print(f"\n📊 Testando diferentes tamanhos de teste...")
        
        acuracias_treino = []
        acuracias_teste = []
        
        for tamanho in tamanhos_teste:
            # Divide os dados
            X_tr, X_te, y_tr, y_te = train_test_split(
                self.dados, self.rotulos, 
                test_size=tamanho, 
                random_state=42,
                stratify=self.rotulos
            )
            
            # Treina modelo
            modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
            modelo.fit(X_tr, y_tr)
            
            # Avalia em treino e teste
            acuracia_tr = accuracy_score(y_tr, modelo.predict(X_tr))
            acuracia_te = accuracy_score(y_te, modelo.predict(X_te))
            
            acuracias_treino.append(acuracia_tr)
            acuracias_teste.append(acuracia_te)
            
            print(f"   Teste {tamanho*100:.0f}%: Treino={acuracia_tr:.3f}, Teste={acuracia_te:.3f}")
        
        # Visualiza os resultados
        plt.figure(figsize=(10, 6))
        tamanhos_pct = [t*100 for t in tamanhos_teste]
        
        plt.plot(tamanhos_pct, acuracias_treino, marker='o', label='Treino', linewidth=2)
        plt.plot(tamanhos_pct, acuracias_teste, marker='s', label='Teste', linewidth=2)
        
        plt.title('Acurácia vs Tamanho do Conjunto de Teste', fontsize=14, fontweight='bold')
        plt.xlabel('Tamanho do Teste (%)')
        plt.ylabel('Acurácia')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('tamanho_teste_vs_acuracia.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   📈 Gráfico salvo: tamanho_teste_vs_acuracia.png")
        
        return self
    
    def analisar_overfitting(self):
        """
        Demonstra o conceito de overfitting.
        """
        print(f"\n⚠️  Analisando Overfitting...")
        
        # Testa árvores com diferentes profundidades
        profundidades = [1, 2, 3, 4, 5, 10, 15, 20]
        acuracias_treino = []
        acuracias_teste = []
        
        for prof in profundidades:
            modelo = DecisionTreeClassifier(max_depth=prof, random_state=42)
            modelo.fit(self.X_treino, self.y_treino)
            
            # Acurácia no treino
            acuracia_tr = accuracy_score(self.y_treino, modelo.predict(self.X_treino))
            acuracias_treino.append(acuracia_tr)
            
            # Acurácia no teste
            acuracia_te = accuracy_score(self.y_teste, modelo.predict(self.X_teste))
            acuracias_teste.append(acuracia_te)
        
        # Visualiza o overfitting
        plt.figure(figsize=(12, 6))
        
        plt.plot(profundidades, acuracias_treino, marker='o', label='Treino', linewidth=2)
        plt.plot(profundidades, acuracias_teste, marker='s', label='Teste', linewidth=2)
        
        plt.title('Overfitting: Acurácia vs Profundidade da Árvore', fontsize=14, fontweight='bold')
        plt.xlabel('Profundidade da Árvore')
        plt.ylabel('Acurácia')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Destaca a região de overfitting
        plt.axvspan(5, 20, alpha=0.2, color='red', label='Região de Overfitting')
        
        plt.tight_layout()
        plt.savefig('analise_overfitting.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   ⚠️  Gráfico salvo: analise_overfitting.png")
        
        print("   📈 Quanto maior a profundidade, maior o risco de overfitting!")
        print("   🎯 O modelo 'decora' os dados de treino mas não generaliza bem.")
        
        return self

def main():
    """
    Executa o experimento interativo completo.
    """
    print("=" * 70)
    print("🔬 EXPERIMENTO INTERATIVO - APRENDIZADO SUPERVISIONADO")
    print("=" * 70)
    
    # Cria e executa o experimento
    experimento = ExperimentoInterativo()
    
    # Executa os experimentos
    experimento.carregar_dados() \
              .dividir_dados() \
              .experimentar_algoritmos() \
              .comparar_algoritmos() \
              .experimentar_profundidade_arvore() \
              .experimentar_tamanho_teste() \
              .analisar_overfitting()
    
    print("\n" + "=" * 70)
    print("✅ EXPERIMENTO INTERATIVO CONCLUÍDO!")
    print("=" * 70)
    print("\n📁 Arquivos gerados:")
    print("   📊 comparacao_algoritmos.png")
    print("   🌳 profundidade_vs_acuracia.png")
    print("   📈 tamanho_teste_vs_acuracia.png")
    print("   ⚠️  analise_overfitting.png")
    
    print("\n🎓 Conceitos demonstrados:")
    print("   • Comparação de algoritmos")
    print("   • Impacto dos hiperparâmetros")
    print("   • Importância da divisão treino/teste")
    print("   • Detecção de overfitting")

if __name__ == "__main__":
    main()
