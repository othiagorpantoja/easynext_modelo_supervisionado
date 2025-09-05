# 🌺 Modelo de Aprendizado Supervisionado - Dataset Iris

Este projeto demonstra os conceitos fundamentais do **Aprendizado Supervisionado** usando o clássico dataset Iris e um modelo de Árvore de Decisão.

## 📚 O que é Aprendizado Supervisionado?

O Aprendizado Supervisionado é uma abordagem de Machine Learning onde um modelo é treinado com dados que já possuem respostas "corretas", conhecidas como **rótulos**. No caso do dataset Iris, os rótulos são as espécies das flores (Setosa, Versicolour e Virginica).

### 🔑 Conceitos Principais

- **Dados de Treino**: Conjunto de dados com características e rótulos conhecidos
- **Modelo**: Algoritmo que aprende padrões nos dados durante o treinamento
- **Generalização**: Capacidade do modelo de fazer previsões precisas em dados nunca vistos
- **Divisão Treino/Teste**: Separação dos dados para treinar e avaliar o modelo

## 🌳 Sobre o Modelo de Árvore de Decisão

O modelo de Árvore de Decisão funciona como um fluxograma, fazendo perguntas sobre as características das flores:

- "O comprimento da pétala é maior que 2 cm?"
- "A largura da sépala é menor que 3 cm?"

Com base nas respostas, o modelo decide a qual espécie a flor pertence.

## 🚀 Como Executar

### 1. Instalação das Dependências

```bash
pip install -r requirements.txt
```

### 2. Execução do Script

```bash
python modelo_supervisionado_iris.py
```

## 📊 O que o Script Faz

### 1. **Carregamento dos Dados**
- Carrega o dataset Iris (150 amostras, 4 características, 3 classes)
- Exibe informações básicas sobre o dataset

### 2. **Exploração dos Dados**
- Estatísticas descritivas
- Distribuição das classes
- Visualizações interativas:
  - Gráfico de pizza das espécies
  - Boxplots das características
  - Scatter plot comprimento vs largura da pétala
  - Matriz de correlação

### 3. **Divisão dos Dados**
- Separa 80% dos dados para treino
- Separa 20% dos dados para teste
- Mantém a proporção das classes (stratify)

### 4. **Treinamento do Modelo**
- Cria e treina uma Árvore de Decisão
- Mostra a importância de cada característica
- Visualiza a árvore de decisão gerada

### 5. **Avaliação do Modelo**
- Calcula a acurácia do modelo
- Gera relatório de classificação detalhado
- Cria matriz de confusão

### 6. **Exemplos de Previsão**
- Demonstra como fazer previsões para novas amostras
- Mostra as probabilidades para cada classe

## 📁 Arquivos Gerados

O script gera automaticamente os seguintes arquivos de visualização:

- `analise_exploratoria_iris.png` - Análise exploratória dos dados
- `arvore_decisao_iris.png` - Visualização da árvore de decisão
- `matriz_confusao_iris.png` - Matriz de confusão do modelo

## 🎯 Resultados Esperados

- **Acurácia**: Geralmente acima de 95%
- **Classes**: 3 espécies (Setosa, Versicolour, Virginica)
- **Características**: 4 medidas (comprimento e largura da sépala e pétala)

## 🔬 Dataset Iris

O dataset Iris é um dos datasets mais famosos em Machine Learning:

- **150 amostras** de flores iris
- **4 características** numéricas:
  - Comprimento da sépala (cm)
  - Largura da sépala (cm)
  - Comprimento da pétala (cm)
  - Largura da pétala (cm)
- **3 classes** (espécies):
  - Setosa
  - Versicolour
  - Virginica

## 🧠 Por que Árvore de Decisão?

A Árvore de Decisão é ideal para este exemplo porque:

1. **Interpretabilidade**: É fácil entender como o modelo toma decisões
2. **Visualização**: Podemos ver exatamente o "fluxograma" de decisões
3. **Eficiência**: Treina rapidamente e faz previsões instantâneas
4. **Robustez**: Funciona bem mesmo com poucos dados

## 📈 Conceitos Demonstrados

Este exemplo ilustra perfeitamente os conceitos de Aprendizado Supervisionado:

- ✅ **Dados com rótulos**: Cada flor tem sua espécie conhecida
- ✅ **Treinamento**: O modelo aprende padrões nos dados de treino
- ✅ **Teste**: Avaliamos em dados nunca vistos
- ✅ **Generalização**: O modelo funciona bem em novas amostras
- ✅ **Interpretabilidade**: Podemos entender como o modelo decide

## 🎓 Próximos Passos

Para aprofundar seus conhecimentos, você pode:

1. **Experimentar outros algoritmos**: Random Forest, SVM, KNN
2. **Ajustar hiperparâmetros**: Profundidade da árvore, critério de divisão
3. **Usar outros datasets**: Wine, Breast Cancer, Digits
4. **Implementar validação cruzada**: Para avaliação mais robusta
5. **Adicionar features**: Criar novas características derivadas

## 📞 Suporte

Este projeto foi desenvolvido pela **EasyNext Informática** como material educacional para demonstrar os conceitos fundamentais de Machine Learning e Aprendizado Supervisionado.

---

*"O aprendizado supervisionado é como ensinar uma criança a reconhecer animais: mostramos exemplos com nomes e ela aprende a identificar padrões para reconhecer novos animais!"* 🌟
# easynext_modelo_supervisionado
