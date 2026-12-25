# CST1510CW2

# CST1510 Data App

A Streamlit web app where users register, log in, browse and search a table of public GitHub repository data, see a dashboard with metrics and charts, add, edit and delete rows, and ask an AI assistant questions about the data. It was built for the CST1510 coursework at Middlesex University.

## About

The app gives users one place to explore and manage data about the repositories of the Python organisation on GitHub, instead of reading raw API output. It is aimed at anyone who wants to compare software projects, for example to see which languages or repositories are the most popular. The data (76 repositories after cleaning) comes from the public GitHub API: https://api.github.com/orgs/python/repos

## Features

- **Secure login**: registration and sign-in with bcrypt-hashed and salted passwords.
- **SQLite database**: full CRUD (create, read, update, delete) using parameterised queries.
- **Data page**: search by any column and sort the rows.
- **Dashboard**: choose a column to group by and a number to measure, see headline metrics and charts, and the most popular repository.
- **Manage page**: add, edit and delete rows.
- **Ask AI page (optional)**: ask questions about the data, answered by an AI model.
- **External data**: fetched from the GitHub API with `fetch_data.py` and loaded with `load_data.py`.
- **Tests**: 13 automated tests with pytest.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI (optional) | Groq API through the `openai` library |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.10 or newer and Git.

```bash
git clone https://github.com/Paryyham1/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python fetch_data.py            # download the data from the API
python load_data.py             # put it in the database
streamlit run main.py           # start the app
```

`DATA/raw.csv` is included, so `python load_data.py` works even without fetching again.

## Configuration

The Ask AI page needs a free API key from console.groq.com. The rest of the app works without it.

Create a file `.streamlit/secrets.toml` and add your own key (this file is private and is never uploaded to GitHub):

```toml
AI_API_KEY = "your key here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to search and sort the data.
3. Open the **Dashboard** page to see metrics and charts.
4. Open the **Manage** page to add, edit or delete rows.
5. Open the **Ask AI** page and ask a question about the data.

## Project Structure

```
CST1510_CW2/
|-- main.py              # login / register page (entry point)
|-- fetch_data.py        # downloads data from the GitHub API
|-- load_data.py         # loads DATA/raw.csv into the database
|-- pages/
|   |-- 1_Data.py        # search and sort the data
|   |-- 2_Dashboard.py   # metrics and charts
|   |-- 3_Manage.py      # add, edit, delete rows
|   `-- 4_Ask_AI.py      # ask questions about the data
|-- app_model/
|   |-- db.py            # database connection
|   |-- schema.py        # creates the tables
|   |-- users.py         # register, login, bcrypt hashing
|   |-- records.py       # CRUD and search on the data table
|   |-- session.py       # login state, require_login()
|   |-- ai.py            # builds the prompt and calls the AI
|   `-- repository.py    # Repository class
|-- DATA/                # raw.csv (the database is created locally)
|-- TEST/test_project.py # 13 automated tests
|-- .streamlit/          # secrets.toml (API key, not committed)
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Tests

```bash
python -m pytest TEST
```

There are 13 tests: 4 for users, 3 for the data functions, 4 for the AI helper (using a fake client, so no real API call is made) and 2 for the Repository class. They use a temporary database, so your real data is not touched.

## Security

- Passwords are hashed and salted with bcrypt, and plain-text passwords are never stored.
- All SQL values use parameterised queries (`?` placeholders) to prevent SQL injection, and column names are checked against the real list first.
- The API key is kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages call `require_login()`, which checks `st.session_state` and stops logged-out users.

## Author

Parham Hajinia · M01152124 · [GitHub](https://github.com/Paryyham1) · Built for CST1510, Middlesex University.

## Acknowledgements

- **Data:** [GitHub REST API](https://docs.github.com/en/rest)
- **Libraries:** [requests](https://requests.readthedocs.io), [Streamlit](https://streamlit.io), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org), [pytest](https://pytest.org)
- **Generative AI:** # CST1510 Data App

A Streamlit web app where users register, log in, browse and search a table of public GitHub repository data, see a dashboard with metrics and charts, add, edit and delete rows, and ask an AI assistant questions about the data. It was built for the CST1510 coursework at Middlesex University.

## About

The app gives users one place to explore and manage data about the repositories of the Python organisation on GitHub, instead of reading raw API output. It is aimed at anyone who wants to compare software projects, for example to see which languages or repositories are the most popular. The data (76 repositories after cleaning) comes from the public GitHub API: https://api.github.com/orgs/python/repos

## Features

- **Secure login**: registration and sign-in with bcrypt-hashed and salted passwords.
- **SQLite database**: full CRUD (create, read, update, delete) using parameterised queries.
- **Data page**: search by any column and sort the rows.
- **Dashboard**: choose a column to group by and a number to measure, see headline metrics and charts, and the most popular repository.
- **Manage page**: add, edit and delete rows.
- **Ask AI page (optional)**: ask questions about the data, answered by an AI model.
- **External data**: fetched from the GitHub API with `fetch_data.py` and loaded with `load_data.py`.
- **Tests**: 13 automated tests with pytest.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI (optional) | Groq API through the `openai` library |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.10 or newer and Git.

```bash
git clone https://github.com/Paryyham1/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python fetch_data.py            # download the data from the API
python load_data.py             # put it in the database
streamlit run main.py           # start the app
```

`DATA/raw.csv` is included, so `python load_data.py` works even without fetching again.

## Configuration

The Ask AI page needs a free API key from console.groq.com. The rest of the app works without it.

Create a file `.streamlit/secrets.toml` and add your own key (this file is private and is never uploaded to GitHub):

```toml
AI_API_KEY = "your key here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to search and sort the data.
3. Open the **Dashboard** page to see metrics and charts.
4. Open the **Manage** page to add, edit or delete rows.
5. Open the **Ask AI** page and ask a question about the data.

## Project Structure

```
CST1510_CW2/
|-- main.py              # login / register page (entry point)
|-- fetch_data.py        # downloads data from the GitHub API
|-- load_data.py         # loads DATA/raw.csv into the database
|-- pages/
|   |-- 1_Data.py        # search and sort the data
|   |-- 2_Dashboard.py   # metrics and charts
|   |-- 3_Manage.py      # add, edit, delete rows
|   `-- 4_Ask_AI.py      # ask questions about the data
|-- app_model/
|   |-- db.py            # database connection
|   |-- schema.py        # creates the tables
|   |-- users.py         # register, login, bcrypt hashing
|   |-- records.py       # CRUD and search on the data table
|   |-- session.py       # login state, require_login()
|   |-- ai.py            # builds the prompt and calls the AI
|   `-- repository.py    # Repository class
|-- DATA/                # raw.csv (the database is created locally)
|-- TEST/test_project.py # 13 automated tests
|-- .streamlit/          # secrets.toml (API key, not committed)
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Tests

```bash
python -m pytest TEST
```

There are 13 tests: 4 for users, 3 for the data functions, 4 for the AI helper (using a fake client, so no real API call is made) and 2 for the Repository class. They use a temporary database, so your real data is not touched.

## Security

- Passwords are hashed and salted with bcrypt, and plain-text passwords are never stored.
- All SQL values use parameterised queries (`?` placeholders) to prevent SQL injection, and column names are checked against the real list first.
- The API key is kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages call `require_login()`, which checks `st.session_state` and stops logged-out users.

## Author

Parham Hajinia · M01152124 · [GitHub](https://github.com/Paryyham1) · Built for CST1510, Middlesex University.

## Acknowledgements

- **Data:** [GitHub REST API](https://docs.github.com/en/rest)
- **Libraries:** [requests](https://requests.readthedocs.io), [Streamlit](https://streamlit.io), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org), [pytest](https://pytest.org)
- **Generative AI:** Grammarly, Grok, and ChatGPT were used to assist with correcting grammar, improving sentence structure, and formatting my draft paragraphs to make them clearer and easier to understand

