# ✈️ Airline Tweet Sentiment Analyzer

> An NLP-powered web application that analyzes airline-related tweets and classifies sentiment using heuristic rules, VADER, or a trained TF-IDF machine-learning model.


![Streamlit](http://localhost:8501/)http://localhost:8501/

---

## 📌 Project Overview

The **Airline Tweet Sentiment Analyzer** is a Natural Language Processing (NLP) project that analyzes sentiment expressed in tweets about airlines. It provides an interactive interface where users can enter a tweet and receive a sentiment prediction.

The app supports multiple sentiment-analysis approaches:

- **Heuristic rules** — a simple rule-based approach using predefined sentiment terms and rules.
- **VADER** — lexicon-based sentiment analysis designed for social-media text.
- **TF-IDF + Machine Learning** — a trained model that uses text features to classify sentiment.

This project demonstrates an NLP workflow—from text exploration and preprocessing to model prediction and web-app presentation.

## 🎯 Objectives

- Understand and apply NLP techniques to short, informal text.
- Explore airline tweet sentiment data.
- Clean and preprocess tweets.
- Compare rule-based, lexicon-based and machine-learning approaches.
- Provide an interactive sentiment-prediction interface.
- Deploy the application through a web browser.

## ✨ Features

- Interactive Streamlit interface.
- Tweet input for sentiment prediction.
- Example tweets for quick testing.
- Multiple prediction approaches (depending on app configuration).
- Sentiment prediction display.
- Deployment through Streamlit Community Cloud.

## 🧰 Tech Stack

| Tool / Library | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Interactive web application |
| Pandas | Data handling and analysis |
| NumPy | Numerical operations |
| NLTK | Natural language processing utilities |
| VADER Sentiment | Lexicon-based sentiment analysis |
| Scikit-learn | TF-IDF and machine-learning pipeline |
| Joblib | Saving and loading the trained model |

## 📊 Dataset

This project is based on the **Twitter US Airline Sentiment** dataset, commonly available through Kaggle.

- Dataset: [Twitter US Airline Sentiment — Kaggle](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment)
- Common columns include tweet text (`text`), sentiment label (`airline_sentiment`) and airline name (`airline`).

> Download the dataset separately if you are running the training or exploratory-analysis notebook. The deployed app may only need the saved model and supporting files.

## 🧠 Sentiment Analysis Approaches

### 1. Heuristic approach
Uses predefined word/rule patterns to estimate tweet sentiment. It is lightweight and useful as a baseline, but may not understand context, sarcasm or complex phrasing.

### 2. VADER
VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon- and rule-based sentiment analyzer particularly suited to social-media text.

### 3. TF-IDF + trained machine-learning model
TF-IDF converts text into numerical features based on word importance. The saved trained model uses those features to predict a sentiment class.

The app loads its saved model from:

```text
sentiment_model.joblib
```

Ensure the model file and any other required supporting files are included in the repository and match the app's code.

## 🗂️ Project Structure

```text
airline-tweet-sentiment-analyzer/
│
├── app.py                       # Streamlit application
├── nlp_utils.py                 # Text processing / supporting functions
├── sentiment_model.joblib        # Saved trained model (if required)
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
└── .gitignore                    # Files excluded from Git (recommended)
```

> Adjust this structure to match your actual repository. Include any additional model or vectorizer files required by the app.

## ⚙️ Installation and Setup

### Prerequisites

- Python (compatible with your installed libraries and model).
- Git (recommended for deployment).
- A code editor such as Visual Studio Code.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/airline-tweet-sentiment-analyzer.git
cd airline-tweet-sentiment-analyzer
```

Replace `YOUR-USERNAME` with your GitHub username and use your actual repository URL.

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL, typically:

```text
http://localhost:8501
```

Open that URL in your browser.

## 🚀 Deploy on Streamlit Community Cloud

1. Push the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](http://localhost:8501/).
3. Sign in with GitHub.
4. Select **Create app**.
5. Choose your repository and branch.
6. Set the main file path to `app.py`.
7. Click **Deploy**.
8. Wait for installation and deployment to finish.

Streamlit will provide a shareable web-app URL.

## 📷 Application Screenshot

Add a screenshot of your running app here. For example, save it as `images/app-screenshot.png` and use:

```md
![Airline Tweet Sentiment Analyzer](images/app-screenshot.png)
```

## 🧪 Example Tweets

| Tweet | Illustrative sentiment |
|---|---|
| “The flight was great and the crew was amazing!” | Positive |
| “My flight was delayed and customer service was terrible.” | Negative |
| “My flight is scheduled for tomorrow morning.” | Neutral / model-dependent |

> Predictions depend on the selected approach and model. These examples are illustrative, not guaranteed outputs.

## 🔍 Limitations

- Sentiment prediction may misinterpret sarcasm, slang, spelling errors, context or mixed emotions.
- Heuristic rules and VADER rely on lexicons and rules and may not understand all context.
- Machine-learning predictions depend on training data, model quality and preprocessing.
- The dataset may not represent all airlines, customers, languages or time periods.
- This is an educational demonstration, not a definitive measure of customer opinion.

## 🔮 Future Improvements

- Add more model types and compare results.
- Display confidence scores or model-specific sentiment scores.
- Add batch analysis for uploaded CSV files.
- Add charts showing sentiment distributions.
- Improve preprocessing and handling of negation, slang and emojis.
- Add datasets and evaluate generalization.
- Improve app design and accessibility.

## 👨‍💻 Author

**Student NLP Project — PR1**

Created as a practical Natural Language Processing project to explore tweet sentiment classification and Streamlit deployment.

## 📄 License

This repository is intended for educational and project-demonstration purposes. Add a license file if you intend to grant others specific rights to use, modify or distribute your code.

---

⭐ If you find this project useful, feel free to star the repository!
