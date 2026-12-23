# 🌸 Iris Flower Classification

A machine learning project that classifies iris flowers into three species using sepal and petal measurements.

## Project Overview

Eight classification algorithms were trained and evaluated to identify the most successful model for iris species classification.

## Dataset

- **Source:** UCI Machine Learning Repository
- **Original samples:** 150
- **Processed samples:** 147
- **Features:** 4
- **Classes:** 3

## Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 100% |
| Macro Precision | 100% |
| Macro Recall | 100% |
| Macro F1 Score | 100% |

MultinomialNB and KNeighborsClassifier achieved perfect classification on the 30-sample test set. MultinomialNB was selected for deployment.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## Application

![Iris Flower Classification](prediction.png)

The interactive Streamlit application predicts iris species based on four floral measurements.

## Live Application

[Launch Botanical AI](https://iris-flower-classification-onder.streamlit.app)

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```text
Iris-Flower-Classification/
├── 4-IrisFlowerClassification.ipynb
├── iris_model.pkl
├── app.py
├── requirements.txt
└── README.md
```

## Dataset Source

[UCI Machine Learning Repository – Iris Dataset](https://archive.ics.uci.edu/dataset/53/iris)

## Author

**Önder Coşkun | Data Scientist**
