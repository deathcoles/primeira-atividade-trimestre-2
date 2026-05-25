import pandas as pd
from sklearn.impute import SimpleImputer

def tratar_valores_ausentes(df):
    """
    Preenche valores nulos em colunas específicas usando a mediana.
    """
    # Utilizando o SimpleImputer do scikit-learn, que é otimizado para pipelines de ML
    imputer_mediana = SimpleImputer(strategy='median')
    
    colunas_com_nulos = ['Classificação de Usuários', 'Idade Recomendada']
    
    # Aplicando a transformação mantendo o formato de DataFrame (o scikit retorna numpy array)
    df[colunas_com_nulos] = imputer_mediana.fit_transform(df[colunas_com_nulos])
    
    print("[02_imputacao] Valores ausentes tratados com a mediana.")
    return df