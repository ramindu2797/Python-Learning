# Phase 8 — Deep learning

**Weeks 49–57 · ~45 sessions (+19 optional ★: 8.13–8.17, frontier topics from Stanford CS336, CS224N and CS231n)** · install first: `pip install -r requirements/phase08_dl.txt`

From a neural network written in pure NumPy to a small GPT trained from scratch — so that when you use large pretrained models in Phase 9, you know exactly what's inside them. Everything runs on a laptop CPU; a GPU just makes it faster.

| # | Lesson | Practice | Sessions |
|---|---|---|---|
| 8.01 | [Neural networks from scratch](8.01_nn_from_scratch/8.01_nn_from_scratch_lesson.ipynb) | [practice](8.01_nn_from_scratch/8.01_nn_from_scratch_practice.ipynb) | 5 |
| 8.02 | [PyTorch tensors and autograd](8.02_pytorch_tensors_autograd/8.02_pytorch_tensors_autograd_lesson.ipynb) | [practice](8.02_pytorch_tensors_autograd/8.02_pytorch_tensors_autograd_practice.ipynb) | 4 |
| 8.03 | [Modules, datasets and the training loop](8.03_training_loop/8.03_training_loop_lesson.ipynb) | [practice](8.03_training_loop/8.03_training_loop_practice.ipynb) | 4 |
| 8.04 | [Training well: optimisers, regularisation, debugging](8.04_training_well/8.04_training_well_lesson.ipynb) | [practice](8.04_training_well/8.04_training_well_practice.ipynb) | 5 |
| 8.05 | [Convolutional networks](8.05_cnns/8.05_cnns_lesson.ipynb) | [practice](8.05_cnns/8.05_cnns_practice.ipynb) | 4 |
| 8.06 | [Deep learning for tabular data](8.06_tabular_dl/8.06_tabular_dl_lesson.ipynb) | [practice](8.06_tabular_dl/8.06_tabular_dl_practice.ipynb) | 3 |
| 8.07 | [Sequence models: RNNs and LSTMs](8.07_rnns/8.07_rnns_lesson.ipynb) | [practice](8.07_rnns/8.07_rnns_practice.ipynb) | 4 |
| 8.08 | [Attention and transformers from scratch](8.08_attention_transformers/8.08_attention_transformers_lesson.ipynb) | [practice](8.08_attention_transformers/8.08_attention_transformers_practice.ipynb) | 5 |
| 8.09 | [A tiny GPT](8.09_tiny_gpt/8.09_tiny_gpt_lesson.ipynb) | [practice](8.09_tiny_gpt/8.09_tiny_gpt_practice.ipynb) | 4 |
| 8.10 | [Tokenisation and embeddings](8.10_tokens_embeddings/8.10_tokens_embeddings_lesson.ipynb) | [practice](8.10_tokens_embeddings/8.10_tokens_embeddings_practice.ipynb) | 3 |
| 8.11 | [Transfer learning with Hugging Face](8.11_hugging_face/8.11_hugging_face_lesson.ipynb) | [practice](8.11_hugging_face/8.11_hugging_face_practice.ipynb) | 3 |
| 8.12 | [Experiment hygiene](8.12_experiment_hygiene/8.12_experiment_hygiene_lesson.ipynb) | [practice](8.12_experiment_hygiene/8.12_experiment_hygiene_practice.ipynb) | 2 |
| 8.13 | [Modern transformer architecture and inference ★](8.13_modern_transformers_and_inference/8.13_modern_transformers_and_inference_lesson.ipynb) | [practice](8.13_modern_transformers_and_inference/8.13_modern_transformers_and_inference_practice.ipynb) | 4 |
| 8.14 | [Scaling laws and data ★](8.14_scaling_laws_and_data/8.14_scaling_laws_and_data_lesson.ipynb) | [practice](8.14_scaling_laws_and_data/8.14_scaling_laws_and_data_practice.ipynb) | 3 |
| 8.15 | [Post-training: SFT, LoRA, preferences, quantization ★](8.15_post_training/8.15_post_training_lesson.ipynb) | [practice](8.15_post_training/8.15_post_training_practice.ipynb) | 5 |
| 8.16 | [Self-supervised and contrastive learning ★](8.16_self_supervised_learning/8.16_self_supervised_learning_lesson.ipynb) | [practice](8.16_self_supervised_learning/8.16_self_supervised_learning_practice.ipynb) | 3 |
| 8.17 | [Generative models: VAEs and diffusion ★](8.17_generative_models/8.17_generative_models_lesson.ipynb) | [practice](8.17_generative_models/8.17_generative_models_practice.ipynb) | 4 |
| ✔ | Checkpoint 8 — from scratch to trained models | [checkpoint/checkpoint8_deep_learning.ipynb](checkpoint/checkpoint8_deep_learning.ipynb) | 4 |

Datasets: scikit-learn's built-in digits (offline), `credit_default.csv`, `daily_sales.csv`, and — as a text corpus — the lessons of this very course. 8.11 downloads a small pretrained model and dataset from Hugging Face (needs internet, ~300 MB).

## Done when

You can write a training loop from memory, debug a model that won't learn, explain every line of a transformer block, and fine-tune a pretrained model for a text-classification task.
