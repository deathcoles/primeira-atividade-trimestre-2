from sklearn.preprocessing import StandardScaler
import pandas as pd

def aplicar_normalizacao(X_train, X_test):
    """
    Aplica o Z-Score (StandardScaler) apenas nas variáveis contínuas numéricas.
    """
    # Identifica variáveis contínuas (excluindo as binárias e dummies que já estão entre 0 e 1)
    colunas_continuas = ['Classificação de Usuários', 'Vendas Globais', 'Idade Recomendada']
    
    scaler = StandardScaler()
    
    # Fit apenas no TREINO (para calcular média e desvio padrão reais)
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    
    # Aplicando a transformação
    X_train_scaled[colunas_continuas] = scaler.fit_transform(X_train[colunas_continuas])
    
    # Aplicando o transform (utilizando a média/desvio do treino) no TESTE
    X_test_scaled[colunas_continuas] = scaler.transform(X_test[colunas_continuas])
    
    print("[05_normalizacao] Variáveis contínuas padronizadas via Z-Score.")
    return X_train_scaled, X_test_scaled