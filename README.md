# 🇯🇵 Japanese Challenge AI

Japanese Challenge AI is a Machine Learning and AI-powered economic competitiveness analysis platform inspired by the book _The Japanese Challenge_ by Hakan Hedberg.

The project evaluates countries based on economic, industrial, technological and innovation indicators, generating a custom score called **JCCS (Japanese Challenge Competitiveness Score)** and producing forecasts for future competitiveness.

---

## 🎯 Project Objective

The goal of this project is to transform the core ideas presented in _The Japanese Challenge_ into a data-driven framework capable of:

- Measuring national competitiveness
- Comparing countries using real economic indicators
- Generating AI-powered economic insights
- Forecasting future competitiveness rankings
- Visualizing results through an interactive dashboard

---

## 📚 Inspiration

The project is based on the key factors highlighted in _The Japanese Challenge_:

- Industrial strength
- Export competitiveness
- Technological innovation
- Research & Development investment
- Long-term economic planning
- Productivity and continuous improvement

These concepts were translated into measurable indicators using World Bank data.

---

## 🏗️ Project Architecture

```text
World Bank Data
        ↓
Data Collection
        ↓
Feature Engineering
        ↓
JCCS Calculation
        ↓
Historical Dataset
        ↓
Machine Learning
        ↓
Forecast 2030
        ↓
Gemini AI Analysis
        ↓
Streamlit Dashboard
```

---

## 📊 JCCS (Japanese Challenge Competitiveness Score)

The JCCS is a custom economic competitiveness index created for this project.

### Indicators Used

| Indicator         | Description                         |
| ----------------- | ----------------------------------- |
| R&D Spending      | Research and Development investment |
| High-Tech Exports | Technological export capacity       |
| Industry GDP      | Industrial participation in GDP     |
| Exports GDP       | Export strength                     |
| GDP Growth        | Economic growth rate                |

---

## 🤖 Artificial Intelligence Features

### Country Analysis

Uses Google's Gemini API to explain:

- Country strengths
- Weaknesses
- Economic opportunities
- Competitiveness profile

### Country Comparison

AI-generated comparison between two countries:

- Economic performance
- Innovation capacity
- Industrial strength
- Strategic advantages

### Forecast Analysis

AI interprets future competitiveness trends and explains possible economic outcomes.

---

## 🧠 Machine Learning Pipeline

The project includes a Machine Learning pipeline capable of forecasting future JCCS scores.

### Workflow

```text
Historical Data
        ↓
Feature Engineering
        ↓
JCCS Creation
        ↓
Model Training
        ↓
Forecast Generation
```

### Model

```text
Random Forest Regressor
```

### Performance

```text
R² Score: 0.9825

MAE: 0.0118
```

---

## 🔮 Forecasting

The system generates future competitiveness projections based on historical economic trends.

Current implementation:

```text
Historical JCCS
        ↓
Trend Analysis
        ↓
Forecast 2030
```

Example output:

| Country        | Forecast JCCS 2030 |
| -------------- | -----------------: |
| South Korea    |              58.46 |
| Singapore      |              56.98 |
| China          |              38.08 |
| United Kingdom |              34.53 |
| Japan          |              34.37 |

---

## 📈 Dashboard Features

### Available Visualizations

- Competitiveness Ranking
- Country Analysis
- Interactive Radar Chart
- AI Economic Insights
- AI Country Comparison
- Historical Analysis
- Forecast 2030 Ranking
- Forecast Bar Charts

---

## 🛠️ Tech Stack

### Data Science

- Python
- Pandas
- NumPy
- Scikit-Learn

### Data Sources

- World Bank API

### Artificial Intelligence

- Google Gemini

### Visualization

- Streamlit
- Matplotlib
- Plotly

### Deployment

- GitHub
- Streamlit Community Cloud

---

## 📂 Project Structure

```text
japanese-challenge-ai/

├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── processed/
│       ├── jccs_real_ranking.csv
│       ├── jccs_history.csv
│       └── jccs_forecast_2030.csv
│
├── models/
│   └── jccs_model.pkl
│
├── src/
│   ├── data/
│   ├── features/
│   ├── models/
│   ├── dashboard/
│   └── llm/
│
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/japanese-challenge-ai.git

cd japanese-challenge-ai
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Running the Dashboard

```bash
streamlit run app.py
```

---

## 🌎 Data Source

World Bank Open Data:

https://data.worldbank.org/

---

## 🎓 Learning Outcomes

This project was built as a practical study of:

- Machine Learning
- Economic Forecasting
- Feature Engineering
- AI-Powered Analytics
- Data Visualization
- Streamlit Applications
- API Integration
- Economic Data Analysis
- Custom Index Construction
- End-to-End ML Pipelines

---

## 👨‍💻 Author

Developed as part of a Machine Learning and AI Engineering portfolio focused on real-world economic analysis and forecasting.
