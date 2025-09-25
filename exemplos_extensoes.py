# ===============================================================================
# EXEMPLOS DE EXTENSÕES E MELHORIAS - ANÁLISE DE VENDAS
# ===============================================================================
# Este arquivo contém exemplos de como estender e melhorar a análise básica
# ===============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import sqlite3


# EXTENSÃO 1: ANÁLISE DE TENDÊNCIAS E PREVISÕES
def analise_tendencias(df_vendas):
    """
    Analisa tendências de crescimento e calcula previsões simples
    """
    print("\n📈 ANÁLISE DE TENDÊNCIAS")
    print("="*50)
    
    # Agrupar vendas por mês para análise de tendência
    vendas_mensais = df_vendas.groupby(df_vendas['data_venda'].dt.to_period('M'))['valor_venda'].sum()
    
    # Calcular crescimento mês a mês
    crescimento = vendas_mensais.pct_change() * 100
    crescimento_medio = crescimento.mean()
    
    print(f"📊 Crescimento médio mensal: {crescimento_medio:.2f}%")
    
    # Previsão simples para próximos 3 meses (baseada na média)
    ultima_venda = vendas_mensais.iloc[-1]
    previsoes = []
    
    for i in range(1, 4):
        previsao = ultima_venda * (1 + crescimento_medio/100) ** i
        previsoes.append(previsao)
        print(f"🔮 Previsão mês +{i}: R$ {previsao:.2f}")
    
    return vendas_mensais, crescimento, previsoes

# EXTENSÃO 2: ANÁLISE DE CLIENTES (SIMULADA)

def simular_dados_clientes(df_vendas):
    """
    Simula dados de clientes para análises mais avançadas
    """
    print("\n👥 SIMULANDO DADOS DE CLIENTES")
    print("="*50)
    
    # Simular IDs de clientes (alguns clientes fazem múltiplas compras)
    np.random.seed(42)  # Para reprodutibilidade
    clientes_unicos = [f"Cliente_{i:03d}" for i in range(1, 11)]  # 10 clientes únicos
    
    # Atribuir clientes às vendas (alguns clientes aparecem mais vezes)
    pesos = np.array([0.15, 0.12, 0.10, 0.10, 0.08, 0.08, 0.08, 0.08, 0.08, 0.13])
    df_vendas_clientes = df_vendas.copy()
    df_vendas_clientes['cliente_id'] = np.random.choice(
        clientes_unicos, 
        size=len(df_vendas), 
        p=pesos
    )
    
    return df_vendas_clientes

def analise_clientes(df_vendas_clientes):
    """
    Realiza análise RFM (Recência, Frequência, Valor Monetário)
    """
    print("\n💰 ANÁLISE RFM DE CLIENTES")
    print("="*50)
    
    # Data de referência para cálculo de recência
    data_referencia = df_vendas_clientes['data_venda'].max()
    
    # Calcular métricas RFM
    rfm = df_vendas_clientes.groupby('cliente_id').agg({
        'data_venda': lambda x: (data_referencia - x.max()).days,  # Recência
        'id_venda': 'count',  # Frequência
        'valor_venda': 'sum'  # Valor Monetário
    })
    
    rfm.columns = ['Recencia', 'Frequencia', 'Valor_Monetario']
    
    # Classificar clientes em quartis
    rfm['R_Score'] = pd.qcut(rfm['Recencia'], 4, labels=[4,3,2,1])  # Invertido: menor recência = melhor
    rfm['F_Score'] = pd.qcut(rfm['Frequencia'].rank(method='first'), 4, labels=[1,2,3,4])
    rfm['M_Score'] = pd.qcut(rfm['Valor_Monetario'], 4, labels=[1,2,3,4])
    
    # Criar segmentos de clientes
    rfm['Segmento'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
    
    print("🏆 Top 5 Clientes por Valor:")
    top_clientes = rfm.nlargest(5, 'Valor_Monetario')
    for cliente, row in top_clientes.iterrows():
        print(f"   • {cliente}: R$ {row['Valor_Monetario']:.2f} ({row['Frequencia']} compras)")
    
    return rfm

def analise_correlacoes(df_vendas):
    """
    Analisa correlações entre diferentes variáveis
    """
    print("\n🔗 ANÁLISE DE CORRELAÇÕES")
    print("="*50)
    
    # Criar variáveis numéricas para correlação
    df_corr = df_vendas.copy()
    df_corr['mes_num'] = df_corr['data_venda'].dt.month
    df_corr['dia_semana'] = df_corr['data_venda'].dt.dayofweek
    
    # Encoding das categorias
    df_corr['categoria_encoded'] = pd.Categorical(df_corr['categoria']).codes
    
    # Calcular correlações
    correlacoes = df_corr[['valor_venda', 'mes_num', 'dia_semana', 'categoria_encoded']].corr()
    
    print("📊 Matriz de Correlações:")
    print(correlacoes.round(3))
    
    return correlacoes

def exportar_para_excel(df_vendas, vendas_categoria, vendas_mes):
    """
    Exporta análises para arquivo Excel com múltiplas abas
    """
    print("\n📄 EXPORTANDO PARA EXCEL")
    print("="*50)
    
    try:
        with pd.ExcelWriter('relatorio_vendas.xlsx', engine='openpyxl') as writer:
            # Aba 1: Dados brutos
            df_vendas.to_excel(writer, sheet_name='Dados_Brutos', index=False)
            
            # Aba 2: Análise por categoria
            vendas_categoria.to_excel(writer, sheet_name='Analise_Categoria')
            
            # Aba 3: Análise mensal
            vendas_mes.to_excel(writer, sheet_name='Analise_Mensal', index=False)
            
            # Aba 4: Resumo executivo
            resumo = pd.DataFrame({
                'Métrica': ['Total de Vendas', 'Valor Total', 'Ticket Médio', 'Melhor Categoria'],
                'Valor': [
                    len(df_vendas),
                    f"R$ {df_vendas['valor_venda'].sum():.2f}",
                    f"R$ {df_vendas['valor_venda'].mean():.2f}",
                    vendas_categoria.index[0]
                ]
            })
            resumo.to_excel(writer, sheet_name='Resumo_Executivo', index=False)
        
        print("✅ Relatório exportado como 'relatorio_vendas.xlsx'")
        
    except ImportError:
        print("⚠️ Para exportar para Excel, instale: pip install openpyxl")

def analise_sazonalidade_avancada(df_vendas):
    """
    Análise detalhada de padrões sazonais
    """
    print("\n🌟 ANÁLISE DE SAZONALIDADE AVANÇADA")
    print("="*50)
    
    # Adicionar mais variáveis temporais
    df_sazonal = df_vendas.copy()
    df_sazonal['dia_mes'] = df_sazonal['data_venda'].dt.day
    df_sazonal['dia_semana'] = df_sazonal['data_venda'].dt.day_name()
    df_sazonal['semana_ano'] = df_sazonal['data_venda'].dt.isocalendar().week
    
    # Análise por dia da semana
    vendas_dia_semana = df_sazonal.groupby('dia_semana')['valor_venda'].agg(['sum', 'mean', 'count'])
    print("\n📅 Vendas por Dia da Semana:")
    print(vendas_dia_semana.round(2))
    
    # Análise por trimestre
    vendas_trimestre = df_sazonal.groupby('trimestre')['valor_venda'].agg(['sum', 'mean', 'count'])
    print("\n📊 Vendas por Trimestre:")
    print(vendas_trimestre.round(2))
    
    return df_sazonal, vendas_dia_semana, vendas_trimestre

def exemplo_uso_extensoes():
    """
    Exemplo de como usar as extensões criadas
    """
    print("🚀 EXEMPLO DE USO DAS EXTENSÕES")
    print("="*60)
    
    # Conectar ao banco e carregar dados
    conexao = sqlite3.connect('dados_vendas.db')
    df_vendas = pd.read_sql_query("SELECT * FROM vendas1", conexao)
    df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
    df_vendas['mes'] = df_vendas['data_venda'].dt.month
    df_vendas['trimestre'] = df_vendas['data_venda'].dt.quarter
    
    # Executar extensões
    print("\n1. Análise de Tendências:")
    vendas_mensais, crescimento, previsoes = analise_tendencias(df_vendas)
    
    print("\n2. Simulação e Análise de Clientes:")
    df_clientes = simular_dados_clientes(df_vendas)
    rfm = analise_clientes(df_clientes)
    
    print("\n3. Análise de Correlações:")
    correlacoes = analise_correlacoes(df_vendas)
    
    print("\n4. Análise de Sazonalidade Avançada:")
    df_sazonal, vendas_dia_semana, vendas_trimestre = analise_sazonalidade_avancada(df_vendas)
    
    # Fechar conexão
    conexao.close()
    
    print("\n✅ Todas as extensões executadas com sucesso!")

if __name__ == "__main__":
    exemplo_uso_extensoes()
