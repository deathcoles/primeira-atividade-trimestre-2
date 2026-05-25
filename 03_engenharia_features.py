import pandas as pd

def codificar_categoricas(df):
    """
    Aplica Label Encoding e One-Hot Encoding evitando multicolinearidade.
    """
    # 1. Label Encoding (Mapeamento manual para binárias)
    df['Lançamento no Brasil'] = df['Lançamento no Brasil'].map({'Sim': 1, 'Não': 0})
    
    # 2. One-Hot Encoding com drop_first=True
    df = pd.get_dummies(df, columns=['Gênero', 'Plataforma'], drop_first=True)
    
    print("[03_encoding] Variáveis categóricas transformadas em numéricas.")
    return df