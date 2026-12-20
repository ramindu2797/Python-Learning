# Phase 7 — Machine learning

**Weeks 37–48 · ~61 sessions** · install first: `pip install -r requirements/phase07_ml.txt`

You know the theory. This phase is about turning it into fluent, correct code: implementing the core algorithms from scratch in NumPy (so nothing in scikit-learn is a black box), then using scikit-learn properly — pipelines, honest validation, tuning, interpretation — the way production ML code is written.

Every module follows the same rhythm: **a short recap of the idea → build it from scratch → check against scikit-learn → use the library the right way.**

| # | Lesson | Practice | Sessions |
|---|---|---|---|
| 7.01 | [The ML workflow and problem framing](7.01_ml_workflow/7.01_ml_workflow_lesson.ipynb) | [practice](7.01_ml_workflow/7.01_ml_workflow_practice.ipynb) | 2 |
| 7.02 | [EDA for modelling](7.02_eda_for_modelling/7.02_eda_for_modelling_lesson.ipynb) | [practice](7.02_eda_for_modelling/7.02_eda_for_modelling_practice.ipynb) | 3 |
| 7.03 | [Linear regression: from scratch, scikit-learn, statsmodels](7.03_linear_regression/7.03_linear_regression_lesson.ipynb) | [practice](7.03_linear_regression/7.03_linear_regression_practice.ipynb) | 4 |
| 7.04 | [Bias–variance and regularisation](7.04_regularisation/7.04_regularisation_lesson.ipynb) | [practice](7.04_regularisation/7.04_regularisation_practice.ipynb) | 4 |
| 7.05 | [Logistic regression and classification metrics](7.05_classification_metrics/7.05_classification_metrics_lesson.ipynb) | [practice](7.05_classification_metrics/7.05_classification_metrics_practice.ipynb) | 5 |
| 7.06 | [Feature engineering and pipelines](7.06_pipelines/7.06_pipelines_lesson.ipynb) | [practice](7.06_pipelines/7.06_pipelines_practice.ipynb) | 4 |
| 7.07 | [Model selection: cross-validation and tuning](7.07_model_selection/7.07_model_selection_lesson.ipynb) | [practice](7.07_model_selection/7.07_model_selection_practice.ipynb) | 3 |
| 7.08 | [kNN, Naive Bayes and SVMs](7.08_knn_nb_svm/7.08_knn_nb_svm_lesson.ipynb) | [practice](7.08_knn_nb_svm/7.08_knn_nb_svm_practice.ipynb) | 3 |
| 7.09 | [Decision trees](7.09_decision_trees/7.09_decision_trees_lesson.ipynb) | [practice](7.09_decision_trees/7.09_decision_trees_practice.ipynb) | 3 |
| 7.10 | [Ensembles: random forests and gradient boosting](7.10_ensembles/7.10_ensembles_lesson.ipynb) | [practice](7.10_ensembles/7.10_ensembles_practice.ipynb) | 5 |
| 7.11 | [Imbalanced data and cost-sensitive decisions](7.11_imbalanced_costs/7.11_imbalanced_costs_lesson.ipynb) | [practice](7.11_imbalanced_costs/7.11_imbalanced_costs_practice.ipynb) | 2 |
| 7.12 | [Interpretability](7.12_interpretability/7.12_interpretability_lesson.ipynb) | [practice](7.12_interpretability/7.12_interpretability_practice.ipynb) | 3 |
| 7.13 | [Unsupervised learning: clustering and PCA](7.13_unsupervised/7.13_unsupervised_lesson.ipynb) | [practice](7.13_unsupervised/7.13_unsupervised_practice.ipynb) | 4 |
| 7.14 | [Time-series forecasting with ML](7.14_time_series/7.14_time_series_lesson.ipynb) | [practice](7.14_time_series/7.14_time_series_practice.ipynb) | 3 |
| 7.15 | [Gaussian processes](7.15_gaussian_processes/7.15_gaussian_processes_lesson.ipynb) | [practice](7.15_gaussian_processes/7.15_gaussian_processes_practice.ipynb) | 3 |
| 7.16 | [Saving, serving and documenting models](7.16_persistence_serving/7.16_persistence_serving_lesson.ipynb) | [practice](7.16_persistence_serving/7.16_persistence_serving_practice.ipynb) | 1 |
| 7.17 | [Calibration and conformal prediction](7.17_calibration_and_conformal/7.17_calibration_and_conformal_lesson.ipynb) | [practice](7.17_calibration_and_conformal/7.17_calibration_and_conformal_practice.ipynb) | 3 |
| 7.18 | [Fairness and responsible ML](7.18_fairness_and_responsible_ml/7.18_fairness_and_responsible_ml_lesson.ipynb) | [practice](7.18_fairness_and_responsible_ml/7.18_fairness_and_responsible_ml_practice.ipynb) | 3 |
| ✔ | [Checkpoint 7 — a credit default model, end to end](checkpoint/checkpoint7_credit_model.md) | [checkpoint/checkpoint7_check.ipynb](checkpoint/checkpoint7_check.ipynb) | 5 |

Datasets: `credit_default.csv` (classification), `property_prices.csv` (regression), `daily_sales.csv` (forecasting).

## Done when

You can take a tabular problem from raw CSV to a tuned, honestly validated, explained and saved model — in a clean package with tests — and you can implement linear/logistic regression, a decision tree, gradient boosting, k-means, PCA and a GP from scratch when asked.
