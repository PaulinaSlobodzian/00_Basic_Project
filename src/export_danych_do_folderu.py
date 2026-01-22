from sklearn.datasets import load_iris, load_diabetes
import pandas as pd
import os

# Tworzymy ścieżkę do folderu data (wychodzimy z src do góry)
data_dir = os.path.join('..', 'data')
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# 1. Pobieramy Irysy
iris = load_iris()
iris_df = pd.DataFrame(iris.data, columns=iris.feature_names)
iris_df['species'] = iris.target
iris_df.to_csv(os.path.join(data_dir, 'iris.csv'), index=False)

# 2. Pobieramy Cukrzycę (Diabetes)
diabetes = load_diabetes()
diabetes_df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
diabetes_df['target'] = diabetes.target
diabetes_df.to_csv(os.path.join(data_dir, 'diabetes.csv'), index=False)

print("✅ Pliki iris.csv oraz diabetes.csv zostały zapisane w folderze /data!")