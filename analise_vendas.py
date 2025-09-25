
# ANÁLISE DE DADOS DE VENDAS - EMPRESA DE VAREJO
# Descrição: Sistema completo para análise de dados de vendas do último ano
# utilizando SQLite, Pandas, Matplotlib e Seaborn

# Importação das bibliotecas necessárias e que foram pedidas no enunciado
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np # Importado para o exemplo de extensão fazendo a correlação
from datetime import datetime, timedelta # Importado para o exemplo de extensão fazendo a correlação
import warnings # Importado para o exemplo de extensão fazendo a correlação

# Configurações gerais
warnings.filterwarnings('ignore') # isso serve para ignorar os avisos que aparecem no console
plt.style.use('seaborn-v0_8') # isso serve para usar o estilo do seaborn
sns.set_palette("husl") # isso serve para usar a paleta de cores do seaborn

# PASSO 1: CONEXÃO COM BANCO DE DADOS E CRIAÇÃO DA TABELA

def conectar_banco_dados():
    #Estabelece conexão com o banco de dados SQLite
    #Retorna: conexão e cursor do banco
    print("Conectando ao banco de dados...")
    
    # Conectar ao banco de dados (cria se não existir) requisito do enunciado
    conexao = sqlite3.connect('dados_vendas.db')
    cursor = conexao.cursor()
    
    print("Conexão estabelecida com sucesso!")
    return conexao, cursor

def criar_tabela_vendas(cursor):
    #Cria a tabela de vendas no banco de dados requisito do enunciado
    print("Criando tabela de vendas...")
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vendas1 (
            id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
            data_venda DATE,
            produto TEXT,
            categoria TEXT,
            valor_venda REAL
        )
    ''')
    
    print("Tabela criada com sucesso!")

def inserir_dados_vendas(cursor, conexao):
    #Insere dados de exemplo na tabela de vendas requisito do enunciado

    print("Inserindo dados de vendas...")
    
    # Verificar se já existem dados na tabela
    cursor.execute("SELECT COUNT(*) FROM vendas1")
    count = cursor.fetchone()[0]
    
    if count == 0:
        # Inserir dados de exemplo
        cursor.execute('''
            INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
            ('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
            ('2023-01-05', 'Produto B', 'Roupas', 350.00),
            ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
            ('2023-03-15', 'Produto D', 'Livros', 200.00),
            ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
            ('2023-04-02', 'Produto F', 'Roupas', 400.00),
            ('2023-05-05', 'Produto G', 'Livros', 150.00),
            ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
            ('2023-07-20', 'Produto I', 'Roupas', 600.00),
            ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
            ('2023-09-30', 'Produto K', 'Livros', 300.00),
            ('2023-10-05', 'Produto L', 'Roupas', 450.00),
            ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
            ('2023-12-20', 'Produto N', 'Livros', 250.00)
        ''')
        
        # Confirmar as mudanças
        conexao.commit()
        print("Dados inseridos com sucesso!")
    else:
        print("ℹDados já existem na tabela")

# PASSO 2: EXPLORAÇÃO E PREPARAÇÃO DOS DADOS

def carregar_dados_pandas(conexao):
    # Carrega os dados do SQLite para um DataFrame do Pandas
    # Retorna: DataFrame com os dados de vendas
    print("Carregando dados no Pandas...")
    
    # Carregar dados em um DataFrame
    df_vendas = pd.read_sql_query("SELECT * FROM vendas1", conexao)
    
    # Converter coluna de data para datetime
    df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
    
    # Adicionar colunas derivadas
    df_vendas['mes'] = df_vendas['data_venda'].dt.month
    df_vendas['mes_nome'] = df_vendas['data_venda'].dt.strftime('%B')
    df_vendas['trimestre'] = df_vendas['data_venda'].dt.quarter
    
    print("Dados carregados com sucesso!")
    return df_vendas

def explorar_dados(df_vendas):

    # Explora a estrutura e características dos dados
    print("\n" + "="*60)
    print("EXPLORAÇÃO DOS DADOS")
    print("="*60)
    
    # Informações básicas do dataset
    print("\nInformações Gerais:")
    print(f"   • Total de registros: {len(df_vendas)}")
    print(f"   • Período: {df_vendas['data_venda'].min()} a {df_vendas['data_venda'].max()}")
    print(f"   • Colunas: {list(df_vendas.columns)}")
    
    # Estrutura dos dados
    print("\nEstrutura dos Dados:")
    print(df_vendas.info())
    
    # Primeiras linhas
    print("\nPrimeiras 5 linhas:")
    print(df_vendas.head())
    
    # Estatísticas descritivas
    print("\nEstatísticas Descritivas:")
    print(df_vendas.describe())
    
    # Verificar valores nulos
    print("\nValores Nulos:")
    print(df_vendas.isnull().sum())
    
    # Categorias únicas
    print("\nCategorias de Produtos:")
    print(df_vendas['categoria'].value_counts())

# 
# PASSO 3: ANÁLISE DOS DADOS
# 

def analise_vendas_por_categoria(df_vendas):
    """
    Analisa vendas por categoria de produto
    """
    print("\n" + "="*60)
    print("ANÁLISE POR CATEGORIA")
    print("="*60)
    
    # Vendas por categoria
    vendas_categoria = df_vendas.groupby('categoria').agg({
        'valor_venda': ['sum', 'mean', 'count'],
        'id_venda': 'count'
    }).round(2)
    
    vendas_categoria.columns = ['Total_Vendas', 'Valor_Medio', 'Qtd_Vendas', 'Qtd_Produtos']
    vendas_categoria = vendas_categoria.sort_values('Total_Vendas', ascending=False)
    
    print("\nResumo por Categoria:")
    print(vendas_categoria)
    
    # Participação percentual
    vendas_categoria['Participacao_%'] = (
        vendas_categoria['Total_Vendas'] / vendas_categoria['Total_Vendas'].sum() * 100
    ).round(2)
    
    print("\nParticipação Percentual:")
    for categoria, row in vendas_categoria.iterrows():
        print(f"   • {categoria}: {row['Participacao_%']}% (R$ {row['Total_Vendas']:,.2f})")
    
    return vendas_categoria

def analise_vendas_por_mes(df_vendas):
    #Analisa vendas por mês
    print("\n" + "="*60)
    print("ANÁLISE TEMPORAL (MENSAL)")
    print("="*60)
    
    # Vendas por mês
    vendas_mes = df_vendas.groupby(['mes', 'mes_nome']).agg({
        'valor_venda': ['sum', 'mean', 'count']
    }).round(2)
    
    vendas_mes.columns = ['Total_Vendas', 'Valor_Medio', 'Qtd_Vendas']
    vendas_mes = vendas_mes.reset_index()
    vendas_mes = vendas_mes.sort_values('mes')
    
    print("\nVendas Mensais:")
    for _, row in vendas_mes.iterrows():
        print(f"   • {row['mes_nome']}: R$ {row['Total_Vendas']:,.2f} ({row['Qtd_Vendas']} vendas)")
    
    # Identificar melhor e pior mês
    melhor_mes = vendas_mes.loc[vendas_mes['Total_Vendas'].idxmax()]
    pior_mes = vendas_mes.loc[vendas_mes['Total_Vendas'].idxmin()]
    
    print(f"\nMelhor mês: {melhor_mes['mes_nome']} (R$ {melhor_mes['Total_Vendas']:,.2f})")
    print(f"Pior mês: {pior_mes['mes_nome']} (R$ {pior_mes['Total_Vendas']:,.2f})")
    
    return vendas_mes

def analise_produtos_top(df_vendas):
    #Analisa os produtos com melhor desempenho
    print("\n" + "="*60)
    print("TOP PRODUTOS")
    print("="*60)
    
    # Top produtos por valor
    top_produtos = df_vendas.nlargest(5, 'valor_venda')[['produto', 'categoria', 'valor_venda', 'data_venda']]
    
    print("\n💎 Top 5 Vendas por Valor:")
    for _, row in top_produtos.iterrows():
        print(f"   • {row['produto']} ({row['categoria']}): R$ {row['valor_venda']:,.2f}")
    
    return top_produtos

# 
# PASSO 4: VISUALIZAÇÃO DOS DADOS
# 

def criar_visualizacoes(df_vendas, vendas_categoria, vendas_mes):
    """
    Cria visualizações dos dados usando Matplotlib e Seaborn
    """
    print("\n" + "="*60)
    print("📊 CRIANDO VISUALIZAÇÕES")
    print("="*60)
    
    # Configurar o layout das visualizações
    fig = plt.figure(figsize=(20, 15))
    fig.suptitle('ANÁLISE DE VENDAS - DASHBOARD COMPLETO', fontsize=20, fontweight='bold')
    
    # 1. Gráfico de Pizza - Vendas por Categoria
    ax1 = plt.subplot(2, 3, 1)
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    wedges, texts, autotexts = ax1.pie(vendas_categoria['Total_Vendas'], 
                                      labels=vendas_categoria.index,
                                      autopct='%1.1f%%',
                                      colors=colors,
                                      explode=(0.05, 0.05, 0.05))
    ax1.set_title('Distribuição de Vendas por Categoria', fontsize=14, fontweight='bold')
    
    # 2. Gráfico de Barras - Vendas Mensais
    ax2 = plt.subplot(2, 3, 2)
    bars = ax2.bar(vendas_mes['mes_nome'], vendas_mes['Total_Vendas'], 
                   color='#4ECDC4', alpha=0.8)
    ax2.set_title('Vendas Mensais', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Mês')
    ax2.set_ylabel('Valor Total (R$)')
    ax2.tick_params(axis='x', rotation=45)
    
    # Adicionar valores nas barras
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 20,
                f'R$ {height:,.0f}', ha='center', va='bottom', fontsize=10)
    
    # 3. Boxplot - Distribuição de Valores por Categoria
    ax3 = plt.subplot(2, 3, 3)
    sns.boxplot(data=df_vendas, x='categoria', y='valor_venda', ax=ax3, palette='Set2')
    ax3.set_title('Distribuição de Valores por Categoria', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Categoria')
    ax3.set_ylabel('Valor da Venda (R$)')
    ax3.tick_params(axis='x', rotation=45)
    
    # 4. Linha do Tempo - Evolução das Vendas
    ax4 = plt.subplot(2, 3, 4)
    vendas_timeline = df_vendas.groupby('data_venda')['valor_venda'].sum().reset_index()
    ax4.plot(vendas_timeline['data_venda'], vendas_timeline['valor_venda'], 
             marker='o', linewidth=2, markersize=6, color='#FF6B6B')
    ax4.set_title('Evolução Temporal das Vendas', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Data')
    ax4.set_ylabel('Valor da Venda (R$)')
    ax4.tick_params(axis='x', rotation=45)
    
    # 5. Heatmap - Vendas por Categoria e Trimestre
    ax5 = plt.subplot(2, 3, 5)
    heatmap_data = df_vendas.pivot_table(values='valor_venda', 
                                        index='categoria', 
                                        columns='trimestre', 
                                        aggfunc='sum', 
                                        fill_value=0)
    sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax5)
    ax5.set_title('Vendas por Categoria e Trimestre', fontsize=14, fontweight='bold')
    ax5.set_xlabel('Trimestre')
    ax5.set_ylabel('Categoria')
    
    # 6. Gráfico de Barras Horizontais - Quantidade de Vendas por Categoria
    ax6 = plt.subplot(2, 3, 6)
    qtd_categoria = df_vendas['categoria'].value_counts()
    bars_h = ax6.barh(qtd_categoria.index, qtd_categoria.values, color='#96CEB4', alpha=0.8)
    ax6.set_title('Quantidade de Vendas por Categoria', fontsize=14, fontweight='bold')
    ax6.set_xlabel('Quantidade de Vendas')
    ax6.set_ylabel('Categoria')
    
    # Adicionar valores nas barras horizontais
    for i, bar in enumerate(bars_h):
        width = bar.get_width()
        ax6.text(width + 0.1, bar.get_y() + bar.get_height()/2,
                f'{int(width)}', ha='left', va='center', fontsize=10)
    
    # Ajustar layout
    plt.tight_layout()
    plt.subplots_adjust(top=0.93)
    
    # Salvar gráfico
    plt.savefig('dashboard_vendas.png', dpi=300, bbox_inches='tight')
    print("✅ Dashboard salvo como 'dashboard_vendas.png'")
    
    # Mostrar gráfico
    plt.show()

# 
# PASSO 5: CONCLUSÃO E INSIGHTS
# 

def gerar_relatorio_insights(df_vendas, vendas_categoria, vendas_mes):
    """
    Gera relatório final com insights e recomendações
    """
    print("\n" + "="*80)
    print("📋 RELATÓRIO FINAL - INSIGHTS E RECOMENDAÇÕES")
    print("="*80)
    
    # Métricas principais
    total_vendas = df_vendas['valor_venda'].sum()
    media_vendas = df_vendas['valor_venda'].mean()
    qtd_total_vendas = len(df_vendas)
    
    print(f"\n💰 MÉTRICAS PRINCIPAIS:")
    print(f"   • Faturamento Total: R$ {total_vendas:,.2f}")
    print(f"   • Valor Médio por Venda: R$ {media_vendas:,.2f}")
    print(f"   • Quantidade Total de Vendas: {qtd_total_vendas}")
    
    # Insights principais
    categoria_top = vendas_categoria.index[0]
    categoria_participacao = vendas_categoria.iloc[0]['Participacao_%']
    
    melhor_mes = vendas_mes.loc[vendas_mes['Total_Vendas'].idxmax(), 'mes_nome']
    pior_mes = vendas_mes.loc[vendas_mes['Total_Vendas'].idxmin(), 'mes_nome']
    
    print(f"\n🔍 PRINCIPAIS INSIGHTS:")
    print(f"   1. Categoria Líder: {categoria_top} representa {categoria_participacao}% das vendas")
    print(f"   2. Sazonalidade: {melhor_mes} foi o melhor mês, {pior_mes} o pior")
    print(f"   3. Ticket Médio: R$ {media_vendas:.2f} por transação")
    
    # Recomendações estratégicas
    print(f"\n💡 RECOMENDAÇÕES ESTRATÉGICAS:")
    print(f"   1. FOCO EM {categoria_top.upper()}:")
    print(f"      • Ampliar portfólio de produtos eletrônicos")
    print(f"      • Investir em marketing para esta categoria")
    print(f"      • Negociar melhores condições com fornecedores")
    
    print(f"\n   2. MELHORIA NA SAZONALIDADE:")
    print(f"      • Criar campanhas especiais nos meses de baixa ({pior_mes})")
    print(f"      • Aproveitar o momentum do melhor período ({melhor_mes})")
    print(f"      • Implementar promoções sazonais")
    
    print(f"\n   3. OTIMIZAÇÃO DO TICKET MÉDIO:")
    print(f"      • Implementar estratégias de cross-selling")
    print(f"      • Criar combos e pacotes promocionais")
    print(f"      • Programa de fidelidade para clientes")
    
    print(f"\n   4. DIVERSIFICAÇÃO:")
    print(f"      • Expandir categorias com menor participação")
    print(f"      • Testar novos produtos em categorias promissoras")
    print(f"      • Analisar demanda por novas categorias")

# 
# FUNÇÃO PRINCIPAL
# 

def main():
    """
    Função principal que executa toda a análise
    """
    print("🚀 INICIANDO ANÁLISE DE DADOS DE VENDAS")
    print("="*80)
    
    try:
        # Passo 1: Conectar ao banco e criar estrutura
        conexao, cursor = conectar_banco_dados()
        criar_tabela_vendas(cursor)
        inserir_dados_vendas(cursor, conexao)
        
        # Passo 2: Carregar e explorar dados
        df_vendas = carregar_dados_pandas(conexao)
        explorar_dados(df_vendas)
        
        # Passo 3: Realizar análises
        vendas_categoria = analise_vendas_por_categoria(df_vendas)
        vendas_mes = analise_vendas_por_mes(df_vendas)
        top_produtos = analise_produtos_top(df_vendas)
        
        # Passo 4: Criar visualizações
        criar_visualizacoes(df_vendas, vendas_categoria, vendas_mes)
        
        # Passo 5: Gerar relatório final
        gerar_relatorio_insights(df_vendas, vendas_categoria, vendas_mes)
        
        # Fechar conexão
        conexao.close()
        print("\n✅ Análise concluída com sucesso!")
        
    except Exception as e:
        print(f"❌ Erro durante a análise: {str(e)}")
        return False
    
    return True

# 
# EXECUÇÃO DO PROGRAMA
# 

if __name__ == "__main__":
    # Executar análise completa
    sucesso = main()
    
    if sucesso:
        print("\n🎉 ANÁLISE FINALIZADA!")
        print("📊 Dashboard salvo como 'dashboard_vendas.png'")
        print("💾 Banco de dados salvo como 'dados_vendas.db'")
    else:
        print("\n❌ Falha na execução da análise")
