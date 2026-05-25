from sklearn.model_selection import train_test_split

def separar_treino_teste(df, target_col='Preço', test_size=0.2):
    """
    Separa os dados em variáveis preditoras (X) e variável alvo (y).
    """
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    # O random_state garante a reprodutibilidade do experimento
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )
    
    print(f"[04_split] Dados divididos: {len(X_train)} treino, {len(X_test)} teste.")
    return X_train, X_test, y_train, y_test