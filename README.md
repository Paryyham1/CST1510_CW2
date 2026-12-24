# CST1510CW2

# CST1510 Data App

A Streamlit app where users register, log in, browse and search a table of GitHub repository data, see a dashboard, add, edit and delete rows, and ask an AI assistant questions about the data. It is built for the CST1510 coursework.

**Data:** repository details (name, language, stars, forks, open issues, size) fetched with `fetch_data.py` from the GitHub API: https://docs.github.com/en/rest

## Install and run

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

`DATA/raw.csv` is included, so `python load_data.py` works even without fetching again.

## Ask AI page (optional)

Create a file `.streamlit/secrets.toml` and add your own key (this file is private and is never uploaded):

```
AI_API_KEY = "your key here"
```

The page uses a free Groq key from console.groq.com. Without a key, the page shows instructions and the rest of the app still works.

## Tests

```
python -m pytest TEST
```

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py` | home page: register and log in |
| `pages/1_Data.py` | view, search and sort the data |
| `pages/2_Dashboard.py` |