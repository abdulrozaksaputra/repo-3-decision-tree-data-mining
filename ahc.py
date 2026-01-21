ahc.py

Purpose: Implements the Agglomerative Hierarchical Clustering (AHC) algorithm.
"""

"""
ahc.py

Performs Agglomerative Hierarchical Clustering (AHC) on dataset1.csv using different linkage methods.
Suitable for academic submission. Ready to run in VS Code.
"""

# 1. Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage

# 2. Load dataset1.csv
data = pd.read_csv('dataset1.csv')

# 3. Extract Fitur_x and Fitur_y
X = data[['Fitur_x', 'Fitur_y']].values

# 4. Compute Euclidean distance (for demonstration)
from scipy.spatial.distance import pdist, squareform
euclidean_dist = squareform(pdist(X, metric='euclidean'))
# Print the distance matrix (optional)
# print('Euclidean Distance Matrix:\n', euclidean_dist)

# 5. Perform AHC using different linkage methods
linkage_methods = ['single', 'complete', 'average']
titles = ['Single Linkage', 'Complete Linkage', 'Average Linkage']

plt.figure(figsize=(18, 5))
for i, method in enumerate(linkage_methods):
	plt.subplot(1, 3, i+1)
	# Perform hierarchical/agglomerative clustering
	Z = linkage(X, method=method, metric='euclidean')
	# 6. Visualize dendrogram
	dendrogram(Z, labels=data['Data'].values)
	# 7. Add clear titles and labels
	plt.title(f'Dendrogram ({titles[i]})')
	plt.xlabel('Data Point')
	plt.ylabel('Distance')
plt.tight_layout()
plt.show()


# --- Additional Task: Perform AHC on dataset2.csv (Average Linkage) ---
# Load dataset2.csv
data2 = pd.read_csv('dataset2.csv')

# Extract Fitur_x and Fitur_y
X2 = data2[['Fitur_x', 'Fitur_y']].values

# Compute Euclidean distance matrix (optional, for demonstration)
euclidean_dist2 = squareform(pdist(X2, metric='euclidean'))
# print('Euclidean Distance Matrix for dataset2.csv:\n', euclidean_dist2)

# Perform AHC using average linkage
Z2 = linkage(X2, method='average', metric='euclidean')

# Visualize dendrogram for dataset2.csv
plt.figure(figsize=(8, 5))
dendrogram(Z2, labels=data2['Data'].values)
plt.title('Dendrogram (Average Linkage) - dataset2.csv')
plt.xlabel('Data Point')
plt.ylabel('Distance')
plt.tight_layout()
plt.show()

# --- Conclusion ---
print("\nConclusion:")
print("- Dataset 1 was clustered using Single, Complete, and Average Linkage methods. The dendrograms show how clusters are merged at different distances depending on the linkage.")
print("- Dataset 2 was clustered using Average Linkage. The dendrogram visualizes the hierarchical merging process for a larger dataset.")
print("- Dendrograms help interpret the structure and similarity of clusters in both datasets.")
