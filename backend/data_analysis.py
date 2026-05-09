# data_analysis.py
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Example analysis function

def analyze_gene_expression(df: pd.DataFrame, target_gene: str):
    # Assume df has columns: geneA, geneB, ..., target_gene
    X = df.drop(columns=[target_gene])
    y = df[target_gene]
    model = LinearRegression()
    model.fit(X, y)
    predictions = model.predict(X)
    r2 = r2_score(y, predictions)
    return {
        "coefficients": dict(zip(X.columns, model.coef_)),
        "intercept": model.intercept_,
        "r2_score": r2,
    }

# Example usage
if __name__ == "__main__":
    data = {
        "geneA": [1, 2, 3, 4, 5],
        "geneB": [2, 3, 4, 5, 6],
        "target_gene": [3, 5, 7, 9, 11],
    }
    df = pd.DataFrame(data)
    result = analyze_gene_expression(df, "target_gene")
    print(result)
