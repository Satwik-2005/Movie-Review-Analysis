# 🎬 IMDB Movie Review Sentiment Analysis using Simple RNN

An end-to-end Deep Learning application that classifies IMDB movie reviews as **Positive** or **Negative** using a Recurrent Neural Network (RNN). The application provides an interactive web interface built with Streamlit, allowing users to enter movie reviews and instantly receive sentiment predictions.

---

## 📌 Features

- 🎥 Predicts sentiment of movie reviews
- 🧠 Built using a Simple Recurrent Neural Network (RNN)
- 📚 Uses the IMDB Movie Reviews Dataset
- ⚡ Interactive web application with Streamlit
- 🔄 Automatic text preprocessing and sequence padding
- 📈 Displays prediction score along with sentiment

---

## 🛠️ Tech Stack

- Python
- TensorFlow / Keras
- Simple RNN
- NumPy
- Streamlit
- IMDB Dataset

---

## 📂 Project Structure

```
IMDB-Sentiment-Analysis/
│
├── app.py
├── simple_model_rnn.h5
├── requirements.txt
├── README.md
└── notebooks/
```

---

## 🧠 Model Architecture

The model is built using a **Simple Recurrent Neural Network (RNN)** for binary sentiment classification.

Architecture:

- Embedding Layer
- Simple RNN Layer
- Dense Layer
- Sigmoid Activation

Loss Function:

- Binary Crossentropy

Optimizer:

- Adam

Evaluation Metric:

- Accuracy

---

## 📊 Dataset

The project uses the **IMDB Movie Reviews Dataset** available in TensorFlow/Keras.

Dataset Information:

- 50,000 movie reviews
- 25,000 Training Samples
- 25,000 Testing Samples
- Binary Classification
- Labels:
  - Positive (1)
  - Negative (0)

Dataset Source:

https://keras.io/api/datasets/imdb/

---

## ⚙️ How It Works

1. User enters a movie review.
2. Text is converted into lowercase.
3. Words are mapped to integer indices using the IMDB vocabulary.
4. Sequences are padded to a fixed length.
5. The processed review is passed to the trained RNN model.
6. The model predicts the sentiment score.
7. The application displays whether the review is **Positive** or **Negative**.

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/Satwik-2005/imdb-sentiment-analysis.git
cd imdb-sentiment-analysis
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open at:

```
http://localhost:8501
```

---

## 📷 Application Preview

The application provides:

- Text area for entering movie reviews
- One-click sentiment prediction
- Prediction score
- Positive/Negative classification

---

## 📈 Sample Prediction

### Input

```
The movie was absolutely fantastic. The acting and storyline were amazing.
```

Output

```
Sentiment: Positive

Prediction Score: 0.98
```

---

### Input

```
The movie was boring and a complete waste of time.
```

Output

```
Sentiment: Negative

Prediction Score: 0.04
```

---

## 👨‍💻 Author

**Satwik Reddy Kunduru**

GitHub: https://github.com/Satwik-2005

---

## ⭐ If you found this project helpful, don't forget to Star the repository!
