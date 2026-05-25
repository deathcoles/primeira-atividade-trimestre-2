import pandas as pd

def limpar_dados_iniciais(caminho_arquivo):
    """
    Carrega o dataset, remove identificadores únicos e linhas duplicadas.
    """
    df = pd.read_csv(caminho_arquivo)
    
    # Avaliação de dimensões iniciais (Logs)
    linhas_iniciais = df.shape[0]
    
    # 1. Remoção de colunas não informativas
    df_clean = df.drop(columns=['Nome do Jogo'])
    
    # 2. Remoção de duplicatas
    df_clean = df_clean.drop_duplicates()
    linhas_finais = df_clean.shape[0]
    
    print(f"[01_limpeza] Registros removidos por duplicidade: {linhas_iniciais - linhas_finais}")
    
    return df_clean