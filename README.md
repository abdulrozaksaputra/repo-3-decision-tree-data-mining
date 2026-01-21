
# Agglomerative Hierarchical Clustering (AHC) Assignment

## Dataset Description
This project uses two synthetic datasets:
- **dataset1.csv**: Contains 5 data points with two features (`Fitur_x`, `Fitur_y`).
- **dataset2.csv**: Contains 10 data points with two features (`Fitur_x`, `Fitur_y`).
Each row represents a data point to be clustered.

## AHC Method Explanation
Agglomerative Hierarchical Clustering (AHC) is a bottom-up clustering approach. Each data point starts as its own cluster, and pairs of clusters are merged step by step based on their similarity (distance) until all points are grouped into a single cluster. The process is visualized using a dendrogram, which shows the order and distances of merges.

## Linkage Types Used
- **Single Linkage**: Minimum distance between points in two clusters.
- **Complete Linkage**: Maximum distance between points in two clusters.
- **Average Linkage**: Average distance between all pairs of points in two clusters.

## Tools and Libraries
- Python 3.x
- pandas
- numpy
- matplotlib
- scipy

## How to Run the Program
1. Ensure all required libraries are installed:
	```bash
	pip install pandas numpy matplotlib scipy
	```
2. To run the Python script and generate dendrograms:
	```bash
	python ahc.py
	```
3. For interactive analysis and step-by-step explanations, open `ahc.ipynb` in VS Code or Jupyter Notebook and run the cells.

## Academic Purpose
This project is designed for academic purposes to demonstrate the principles and application of Agglomerative Hierarchical Clustering (AHC) using different linkage methods. It helps students understand hierarchical clustering, distance metrics, and dendrogram interpretation.
