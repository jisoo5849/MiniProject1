# Streamlit Mini Project: Exchange Rate App

This mini project uses Streamlit and the Frankfurter Exchange Rates API to look up exchange rates for major currencies.

## Features

- Select a base currency and quote currency
- Enter an amount and request the latest exchange rate
- Display the exchange rate with `st.metric()`
- Show the converted amount and exchange-rate date
- Skip API calls when the same currency is selected
- Show the five most recent lookups
- Display an error message when the API request fails

## Tech Stack

- Python
- Streamlit
- Requests
- Frankfurter Exchange Rates API

## Getting Started

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser.

## API

The app uses the latest exchange-rate endpoint:

```text
https://api.frankfurter.dev/v1/latest
```

Example request:

```text
https://api.frankfurter.dev/v1/latest?base=USD&symbols=KRW
```

## Project Structure

```text
.
|-- app.py
|-- README.md
|-- requirements.txt
`-- .gitignore
```
