# 📊 InVestro – Startup Funding & Investment Analytics Platform

<p align="center">
  <strong>Explore India's Startup Funding Ecosystem Through Data Analytics</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" />
  <img src="https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 🚀 About InVestro

**InVestro** is an interactive startup funding analytics platform designed to explore and understand India's startup investment ecosystem.

The platform transforms startup funding data into meaningful insights through interactive dashboards, visualizations, and detailed analysis. It allows users to explore funding patterns, compare startups, understand investor activity, and discover industry-wise funding trends.

Built using Python and Streamlit, InVestro focuses on making startup funding data easier to explore, analyze, and interpret.

## ✨ Key Features

### 1. 📈 Overall Analysis
Get a comprehensive overview of the startup funding ecosystem.

- Total number of startups.
- Total funding amount.
- Total investors.
- Total industries.
- Year-wise funding analysis.
- Industry-wise funding distribution.
- Top 10 funded startups.
- Year-based filtering for customized analysis.

### 2. 🚀 Startup Analysis
Explore funding information about individual startups.

- Filter startups by industry.
- Search for a specific startup.
- Explore individual startup funding records.
- Analyze available funding information.

### 3. 💰 Investor Analysis
Explore investment activities across different investors.

- Search and select investors.
- Explore associated startup funding records.
- Understand investor participation in the startup ecosystem.

### 4. 📊 Interactive Visualizations

- Interactive charts and graphs.
- Industry-wise funding comparisons.
- Funding trend visualizations.
- Data-driven KPI cards.
- Clean and structured dashboard layout.

### 5. 🎨 User Interface

- Modern dashboard design.
- Custom-styled interface using CSS.
- Organized sidebar navigation.
- Structured analytics sections.
- Responsive dashboard components.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive data visualizations |
| CSS | Dashboard styling |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
InVestro/
│
├── assets/
│   └── style.css
│
├── pages/
│   ├── overall_analysis.py
│   ├── startup_analysis.py
│   └── investor_analysis.py
│
├── utils/
│   ├── charts.py
│   ├── data_loader.py
│   └── helpers.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

*The main application file and dataset are maintained separately in the project root or configured data location.*

---

## ⚙️ Installation & Setup

Follow these steps to run InVestro locally.

### 1. Clone the Repository

```bash
git clone https://github.com/architawasthi99/InVestro---Startup-Analysis-Platform.git
```

### 2. Navigate to the Project Directory

```bash
cd InVestro---Startup-Analysis-Platform
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Dataset

Ensure the startup funding dataset is available at the location expected by the data loader in `utils/data_loader.py`.

The dataset should contain the relevant fields used by the application, such as:

- Startup
- Industry
- Investors
- InvestmentAmount_USD
- Date

### 6. Run the Application

```bash
streamlit run <main_application_file>.py
```

Replace `<main_application_file>.py` with the actual name of your main Streamlit application file.

The application will open in your browser, usually at:

```text
http://localhost:8501
```

---

## 📊 Analytical Objectives

InVestro aims to make startup funding data more accessible and useful by answering questions such as:

- Which industries attract the most startup funding?
- Which startups have received the highest funding?
- How does startup funding change over time?
- Which investors participate in startup funding?
- How is funding distributed across different industries?
- What does the overall startup funding landscape look like?

---

## 🎯 Project Goals

- Build an interactive data analytics dashboard.
- Practice real-world data cleaning and manipulation.
- Develop meaningful visualizations from structured datasets.
- Understand startup funding patterns.
- Present complex data through an intuitive interface.

---

## ⚠️ Disclaimer

InVestro is an educational data analytics project. It provides exploratory insights based on the available startup funding dataset.

It does not provide financial advice, investment recommendations, or predictions of future startup performance. The accuracy of the insights depends on the completeness and reliability of the underlying dataset.

---

## 👨‍💻 Author

**Archit Awasthi**

B.Tech Computer Science & Engineering (Data Science)

- GitHub: [@architawasthi99](https://github.com/architawasthi99)
- LinkedIn: [Archit Awasthi](https://www.linkedin.com/in/archit-awasthi-31b677282/)

---

<p align="center">
  <strong>InVestro – Turning Startup Funding Data into Meaningful Insights.</strong>
</p>