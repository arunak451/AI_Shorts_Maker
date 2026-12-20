# 100 Days of AI & ML – Tamil Shorts scripts

Each script is ~65-80 words (~45-60 s of speech). Edit b01.py ... b10.py, then run `python3 scripts/100days/build.py`.

| Day | Screen title | Topic |
|---|---|---|
| 1 | What is AI? | AI means making machines do tasks that need human-like intelligence. |
| 2 | AI vs ML vs DL | AI is the big field, ML is inside AI, and Deep Learning is inside ML. |
| 3 | 3 Types of ML | Supervised, unsupervised and reinforcement learning. |
| 4 | Why data matters | Data is what models learn from; more good data usually means better models. |
| 5 | Features & Labels | Features are the inputs a model looks at; the label is the answer it must predict. |
| 6 | Training vs Testing | Train on one part of the data and test on unseen data to know real performance. |
| 7 | Why Python for AI? | Python is simple to read and has the best AI libraries. |
| 8 | NumPy in 60 sec | NumPy gives fast arrays and math, the base of most AI libraries. |
| 9 | Pandas in 60 sec | Pandas handles table data like Excel, in Python. |
| 10 | Data Visualization | Charts help you understand data before training any model. |
| 11 | Vectors | A vector is a list of numbers; AI turns everything into vectors. |
| 12 | Matrices | A matrix is a table of numbers; neural networks are mostly matrix multiplication. |
| 13 | Probability | AI rarely says yes or no; it gives probabilities. |
| 14 | Mean, Median, Std | Mean, median and standard deviation summarise data quickly. |
| 15 | Slope & Derivatives | A derivative tells which direction and how fast something changes. |
| 16 | Gradient Descent | Models learn by taking small steps downhill on the error. |
| 17 | Linear Regression | Fit a straight line through data to predict a number. |
| 18 | Loss Function | Loss measures how wrong the model is; training makes it smaller. |
| 19 | Logistic Regression | Despite the name, it classifies: it outputs a yes/no probability. |
| 20 | Classification vs Regression | Regression predicts a number; classification predicts a category. |
| 21 | KNN | Classify a new point by looking at its closest neighbours. |
| 22 | Decision Tree | A tree of yes/no questions that leads to an answer. |
| 23 | Random Forest | Many decision trees vote together for a stronger answer. |
| 24 | SVM | SVM draws the widest possible boundary between two classes. |
| 25 | Naive Bayes | A fast probability-based classifier, classic for spam filtering. |
| 26 | K-Means Clustering | Group similar items without any labels. |
| 27 | PCA | PCA squeezes many features into a few that keep most information. |
| 28 | Overfitting | The model memorises training data and fails on new data. |
| 29 | Underfitting & Bias | Too simple a model misses patterns; balance simplicity and flexibility. |
| 30 | Cross-Validation | Test the model on several different splits for a fair score. |
| 31 | Accuracy, Precision, Recall | Accuracy alone can lie; precision and recall show the real picture. |
| 32 | Confusion Matrix | A 2x2 table showing right and wrong predictions of each kind. |
| 33 | F1 & ROC-AUC | F1 balances precision and recall; AUC scores ranking quality. |
| 34 | Feature Engineering | Creating better input columns often beats a fancier model. |
| 35 | Missing Values | Drop, fill with mean/median, or flag missing data. |
| 36 | Feature Scaling | Put features on a similar range so none dominates unfairly. |
| 37 | Encoding Categories | Turn text categories into numbers with label or one-hot encoding. |
| 38 | Data Leakage | When test information sneaks into training, scores look fake-good. |
| 39 | Hyperparameter Tuning | Settings you choose before training; search them to get the best model. |
| 40 | Scikit-learn | The go-to Python library for classic ML with one simple API. |
| 41 | Gradient Boosting | Trees built one after another, each fixing the previous one's mistakes. |
| 42 | Ensembles | Combining several models usually beats any single one. |
| 43 | Recommendation Systems | Recommend items from similar users or similar items. |
| 44 | Anomaly Detection | Spot rare, unusual data points such as fraud. |
| 45 | Time Series | Data ordered in time, used to forecast the future. |
| 46 | The Perceptron | One artificial neuron: weighted inputs, a sum, and a decision. |
| 47 | Neural Network Layers | Input, hidden and output layers stack neurons into a network. |
| 48 | Activation Functions | Non-linear functions like ReLU let networks learn curves. |
| 49 | Backpropagation | Send the error backwards to find how each weight should change. |
| 50 | Epochs & Batches | The three key training settings explained. |
| 51 | Optimizers & Adam | Smarter ways to update weights; Adam is the common default. |
| 52 | Dropout | Randomly switch off neurons so the network can't just memorise. |
| 53 | PyTorch vs TensorFlow | The two big deep learning frameworks and which to learn first. |
| 54 | Why GPUs? | GPUs do thousands of small math operations in parallel. |
| 55 | CNN | CNNs are networks built for images. |
| 56 | Convolution Filters | A small filter slides over the image to detect patterns. |
| 57 | Pooling | Pooling shrinks feature maps while keeping the strongest signals. |
| 58 | Image Classification | Give the model a photo, get back a label. |
| 59 | Transfer Learning | Start from a model trained on millions of images and adapt it. |
| 60 | Object Detection YOLO | Find every object in a photo and draw a box around it. |
| 61 | Image Segmentation | Label every pixel, not just a box. |
| 62 | Face Recognition | Turn a face into a vector and compare vectors. |
| 63 | Data Augmentation | Create more training data by flipping, rotating and tweaking images. |
| 64 | RNN | Networks with memory for sequences like text and audio. |
| 65 | LSTM | An RNN with gates that decide what to remember and forget. |
| 66 | What is NLP? | NLP teaches computers to understand and generate human language. |
| 67 | Tokenization | Split text into small pieces called tokens before the model reads it. |
| 68 | Word Embeddings | Words become vectors; similar meanings land close together. |
| 69 | Attention | Each word looks at the other words that matter most to it. |
| 70 | Transformers | The 2017 architecture behind ChatGPT, built on attention. |
| 71 | BERT vs GPT | BERT reads text to understand it; GPT writes text one token at a time. |
| 72 | What is an LLM? | A huge transformer trained to predict the next token on internet-scale text. |
| 73 | How ChatGPT is trained | Pretraining, then instruction tuning, then RLHF. |
| 74 | Context Window | The context window is how much text a model can see at once. |
| 75 | Prompt Engineering | Clear role, context, examples and format get much better answers. |
| 76 | Hallucination | LLMs can state false things confidently; always verify. |
| 77 | RAG | Fetch relevant documents first, then let the LLM answer from them. |
| 78 | Vector Databases | Databases that search by meaning using embeddings. |
| 79 | Fine-tuning vs Prompting | Try prompting and RAG first; fine-tune for style or narrow tasks. |
| 80 | LoRA | Train tiny add-on weights instead of the whole model. |
| 81 | AI Agents | An LLM that plans, uses tools and takes actions step by step. |
| 82 | Diffusion Models | Start from noise and remove it step by step, guided by text. |
| 83 | GANs | A generator and a discriminator compete until fakes look real. |
| 84 | Speech Recognition | Turning spoken audio into text, e.g. with Whisper. |
| 85 | TTS & Voice Cloning | Turning text into natural speech and copying a voice from samples. |
| 86 | Multimodal AI | Models that understand text, images, audio and video together. |
| 87 | Reinforcement Learning | An agent learns by trial and error from rewards. |
| 88 | Q-Learning & AlphaGo | How RL learned to beat world champions at Go. |
| 89 | Model Deployment | Getting a trained model out of the notebook and into users' hands. |
| 90 | APIs & Serving | An API lets any app send input and get predictions back. |
| 91 | MLOps | DevOps for ML: versioning, automation and repeatable pipelines. |
| 92 | Monitoring & Drift | Real-world data changes, so deployed models must be watched. |
| 93 | Edge AI | Running AI directly on phones and devices instead of the cloud. |
| 94 | AI Ethics & Bias | Models copy the biases in their data; fairness needs deliberate work. |
| 95 | Deepfakes & Safety | How to spot fakes and use AI responsibly. |
| 96 | Kaggle | Free datasets, notebooks, GPUs and competitions for practice. |
| 97 | Portfolio Projects | Build and share real projects to prove your skills. |
| 98 | AI Career Roles | Data analyst, data scientist, ML engineer, AI engineer and researcher. |
| 99 | Free Learning Resources | The best free courses and sites to keep learning. |
| 100 | Day 100: We did it! | A recap of the whole journey and what to do next. |
