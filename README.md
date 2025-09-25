# 📊 Análise de Dados de Vendas - Empresa de Varejo

## 📋 Descrição do Projeto

Este projeto implementa uma análise completa de dados de vendas para uma empresa de varejo, utilizando Python com as principais bibliotecas de ciência de dados. O sistema analisa padrões de vendas, identifica insights estratégicos e gera visualizações interativas para apoiar a tomada de decisões.

## 🎯 Objetivos

- **Análise de Performance**: Identificar padrões de vendas por categoria e período
- **Insights Estratégicos**: Extrair informações relevantes para melhorar o desempenho
- **Visualização de Dados**: Criar dashboards informativos e interativos
- **Relatórios Executivos**: Gerar recomendações baseadas em dados

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+**: Linguagem principal
- **SQLite**: Banco de dados para armazenamento
- **Pandas**: Manipulação e análise de dados
- **Matplotlib**: Visualizações básicas
- **Seaborn**: Visualizações estatísticas avançadas
- **NumPy**: Operações numéricas

## 📁 Estrutura do Projeto

```
Python Unidade 3/
│
├── analise_vendas.py      # Arquivo principal com toda a análise
├── requirements.txt       # Dependências do projeto
├── README.md             # Documentação do projeto
├── dados_vendas.db       # Banco de dados SQLite (gerado automaticamente)
└── dashboard_vendas.png  # Dashboard gerado (após execução)
```

## 🚀 Como Executar

### 1. Pré-requisitos
- Python 3.8 ou superior instalado
- pip (gerenciador de pacotes Python)

### 2. Instalação das Dependências
```bash
pip install -r requirements.txt
```

### 3. Execução do Projeto
```bash
python analise_vendas.py
```

## 📊 Funcionalidades

### 🔗 Passo 1: Conexão com Banco de Dados
- Criação automática do banco SQLite
- Estruturação da tabela de vendas
- Inserção de dados de exemplo

### 📈 Passo 2: Exploração dos Dados
- Carregamento dos dados no Pandas
- Análise exploratória completa
- Verificação de qualidade dos dados
- Criação de variáveis derivadas (mês, trimestre)

### 🔍 Passo 3: Análises Estatísticas
- **Análise por Categoria**: Vendas totais, médias e participação percentual
- **Análise Temporal**: Evolução mensal das vendas
- **Top Produtos**: Identificação dos produtos mais vendidos
- **Métricas de Performance**: KPIs principais do negócio

### 📊 Passo 4: Visualizações
- **Gráfico de Pizza**: Distribuição de vendas por categoria
- **Gráfico de Barras**: Vendas mensais
- **Boxplot**: Distribuição de valores por categoria
- **Linha do Tempo**: Evolução temporal das vendas
- **Heatmap**: Vendas por categoria e trimestre
- **Barras Horizontais**: Quantidade de vendas por categoria

### 📋 Passo 5: Relatório de Insights
- Métricas principais do negócio
- Insights estratégicos identificados
- Recomendações baseadas em dados
- Sugestões de melhorias

## 📊 Exemplos de Saída

### Métricas Principais
- Faturamento Total: R$ 8.100,00
- Valor Médio por Venda: R$ 578,57
- Quantidade Total de Vendas: 14

### Principais Insights
1. **Eletrônicos** representa a maior fatia das vendas
2. Identificação de sazonalidade nas vendas
3. Análise do ticket médio por transação

### Recomendações Estratégicas
1. Foco na categoria líder (Eletrônicos)
2. Melhoria na sazonalidade
3. Otimização do ticket médio
4. Diversificação do portfólio

## 📈 Visualizações Geradas

O sistema gera um dashboard completo com 6 visualizações:

1. **Pizza Chart**: Participação por categoria
2. **Bar Chart**: Vendas mensais
3. **Box Plot**: Distribuição de valores
4. **Line Chart**: Evolução temporal
5. **Heatmap**: Análise cruzada categoria/trimestre
6. **Horizontal Bar**: Quantidade por categoria

## 🔧 Personalização

### Adicionando Novos Dados
Para adicionar novos dados, modifique a função `inserir_dados_vendas()`:

```python
cursor.execute('''
    INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
    ('2024-01-01', 'Novo Produto', 'Nova Categoria', 1000.00)
''')
```

### Criando Novas Análises
Adicione novas funções de análise seguindo o padrão:

```python
def nova_analise(df_vendas):
    """
    Descrição da nova análise
    """
    # Sua análise aqui
    return resultado
```

### Personalizando Visualizações
Modifique a função `criar_visualizacoes()` para adicionar novos gráficos ou alterar estilos.

## 🎨 Estilo de Código

- **Comentários**: Uso extensivo de `#` para documentação
- **Funções Modulares**: Cada etapa em uma função específica
- **Tratamento de Erros**: Try/except para robustez
- **Prints Informativos**: Feedback visual do progresso
- **Código Limpo**: Seguindo boas práticas Python

## 📝 Logs de Execução

O sistema fornece feedback visual durante a execução:

```
🚀 INICIANDO ANÁLISE DE DADOS DE VENDAS
🔗 Conectando ao banco de dados...
✅ Conexão estabelecida com sucesso!
📊 Criando tabela de vendas...
✅ Tabela criada com sucesso!
📝 Inserindo dados de vendas...
✅ Dados inseridos com sucesso!
```

## 🤝 Contribuição

Para contribuir com o projeto:

1. Fork o repositório
2. Crie uma branch para sua feature
3. Implemente suas melhorias
4. Adicione comentários detalhados
5. Teste thoroughly
6. Submeta um pull request

## 📞 Suporte

Para dúvidas ou sugestões sobre o projeto, consulte:

- Documentação inline no código
- Comentários explicativos em cada função
- Exemplos de uso nas funções

## 🏆 Resultados Esperados

Após a execução, você terá:

- ✅ Banco de dados SQLite criado
- ✅ Análise completa dos dados
- ✅ Dashboard visual salvo como PNG
- ✅ Relatório de insights no terminal
- ✅ Recomendações estratégicas

## 📊 Próximos Passos

Possíveis melhorias futuras:

1. **Interface Web**: Criar dashboard interativo
2. **Mais Dados**: Integrar com APIs de vendas reais
3. **Machine Learning**: Previsões de vendas
4. **Exportação**: Relatórios em PDF/Excel
5. **Alertas**: Notificações automáticas de performance

---

**Desenvolvido para análise de dados de vendas - Python Unidade 3** 🐍📊
