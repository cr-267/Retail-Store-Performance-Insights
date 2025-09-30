# Retail Store Performance Insights

Complete project repository with full writeup, scripts, notebook, and Power BI file (if uploaded).

## What is included
- `docs/` → Full project writeup (Abstract, Introduction, Problem Statement, Objectives, Literature Survey, Implementation, Dataset details, Results, Conclusion, References)
- `data/` → Put `retail_sales_dataset.csv` here (Kaggle link: https://www.kaggle.com/datasets/mohammadtalib786/retail-sales-dataset)
- `notebooks/analysis.ipynb` → Notebook to run the pipeline interactively
- `azure/` → Scripts for blob upload, preprocessing, ML training, Synapse SQL and model output
- `powerbi/` → Power BI `.pbix` file (if present) - `Retail_Insights_Dashboard.pbix`
- `images/` → System architecture and data flow images + Power BI placeholder screenshot
- `requirements.txt` → Python packages required

## How to run locally
1. Clone the repo:
```bash
git clone https://github.com/your-username/Retail-Store-Performance-Insights.git
cd Retail-Store-Performance-Insights
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Place the dataset into `data/retail_sales_dataset.csv` (download from Kaggle link above) or set up your Azure Blob and change the path accordingly.
4. Preprocess data:
```bash
python azure/preprocessing.py
```
5. Train model:
```bash
python azure/ml_model_training.py
```
6. Upload dataset to Azure Blob Storage (optional):
```bash
export AZURE_STORAGE_CONNECTION_STRING="<your-conn-string>"
python azure/blob_upload.py
```
7. Open Power BI file: `powerbi/Retail_Insights_Dashboard.pbix` (Power BI Desktop required)

## How to push to GitHub
```bash
git init
git add .
git commit -m "Initial commit: Retail Store Performance Insights"
git branch -M main
git remote add origin https://github.com/your-username/Retail-Store-Performance-Insights.git
git push -u origin main
```

## Notes
- Change `<YOUR_AZURE_STORAGE_CONNECTION_STRING>` in `azure/blob_upload.py` or set the environment variable `AZURE_STORAGE_CONNECTION_STRING`.
- The code assumes the dataset has columns like `Date`, `Quantity`, `Price_per_Unit`, and `Total_Amount`. If the dataset columns differ, update `azure/preprocessing.py` accordingly.
- If you want me to commit this repo directly to your GitHub (I cannot access your account), I can provide an export zip and exact commands — which are included here.

--
Generated automatically by ChatGPT assistant. 
