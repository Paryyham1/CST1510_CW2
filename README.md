# CST1510CW2

# CST1510 Data App

A Streamlit app where users register, log in, browse and search a table of GitHub repository data, and ask an AI assistant questions about it. It is built for the CST1510 coursework.

**Data:** repository details (name, language, stars, forks, open issues, size) fetched with `fetch_data.py` from the GitHub API: https://docs.github.com/en/rest

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, create a file `.streamlit/secrets.toml` and add your own key (this file is private and is never uploaded):

```
AI_API_KEY = "your key here"
```

The page uses a free Groq key from console.groq.com. Without a key, the page shows instructions and the rest of the app still works.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py` | home page: register and log in |
| `pages/1_Data.py` | view, search and sort the data |
| `pages/4_Ask_AI.py` | chat with an AI about the data |
| `app_model/` | the code: database, users, data, login state, AI |