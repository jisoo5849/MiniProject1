import requests
import streamlit as st


API_URL = "https://api.frankfurter.dev/v1/latest"
CURRENCIES = ["KRW", "USD", "EUR", "JPY", "GBP"]
CURRENCY_NAMES = {
    "KRW": "Korean Won",
    "USD": "US Dollar",
    "EUR": "Euro",
    "JPY": "Japanese Yen",
    "GBP": "British Pound",
}


TEXT = {
    "page_title": "\ud658\uc728 \uc870\ud68c \uc571",
    "caption": "Frankfurter Exchange Rates API\ub97c \uc0ac\uc6a9\ud574 \uc8fc\uc694 \ud1b5\ud654 \ud658\uc728\uc744 \uc870\ud68c\ud569\ub2c8\ub2e4.",
    "base_currency": "\uae30\uc900 \ud1b5\ud654",
    "quote_currency": "\ubcc0\ud658\ud560 \ud1b5\ud654",
    "amount": "\uae08\uc561",
    "button": "\ud658\uc728 \uc870\ud68c\ud558\uae30",
    "same_currency": "\uac19\uc740 \ud1b5\ud654\ub07c\ub9ac\ub294 \ud658\uc728 \uc870\ud68c\uac00 \ud544\uc694 \uc5c6\uc2b5\ub2c8\ub2e4.",
    "date": "\uae30\uc900\uc77c",
    "api_error": "API \uc694\uccad\uc5d0 \uc2e4\ud328\ud588\uc2b5\ub2c8\ub2e4",
    "history": "\ucd5c\uadfc \uc870\ud68c \ub0b4\uc5ed",
}


def fetch_exchange_rate(base: str, quote: str) -> dict:
    response = requests.get(
        API_URL,
        params={"base": base, "symbols": quote},
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    rate = data.get("rates", {}).get(quote)
    if rate is None:
        raise ValueError("API response does not include the requested exchange rate.")

    return {
        "rate": rate,
        "date": data.get("date", "Unknown"),
        "base": data.get("base", base),
        "quote": quote,
    }


st.set_page_config(page_title=TEXT["page_title"], page_icon=":money_with_wings:", layout="centered")

st.title(TEXT["page_title"])
st.caption(TEXT["caption"])

base_currency = st.selectbox(
    TEXT["base_currency"],
    CURRENCIES,
    index=CURRENCIES.index("USD"),
    format_func=lambda code: f"{code} - {CURRENCY_NAMES[code]}",
)

quote_currency = st.selectbox(
    TEXT["quote_currency"],
    CURRENCIES,
    index=CURRENCIES.index("KRW"),
    format_func=lambda code: f"{code} - {CURRENCY_NAMES[code]}",
)

amount = st.number_input(TEXT["amount"], min_value=0.0, value=100.0, step=1.0)

if "history" not in st.session_state:
    st.session_state.history = []

if st.button(TEXT["button"], type="primary"):
    if base_currency == quote_currency:
        st.info(TEXT["same_currency"])
    else:
        try:
            result = fetch_exchange_rate(base_currency, quote_currency)
            converted_amount = amount * result["rate"]

            st.metric(
                label=f"1 {result['base']} =",
                value=f"{result['rate']:,.4f} {result['quote']}",
            )

            st.success(f"{amount:,.2f} {result['base']} = {converted_amount:,.2f} {result['quote']}")
            st.write(f"{TEXT['date']}: {result['date']}")

            st.session_state.history.insert(
                0,
                {
                    "amount": amount,
                    "converted_amount": converted_amount,
                    **result,
                },
            )
            st.session_state.history = st.session_state.history[:5]
        except requests.RequestException as error:
            st.error(f"{TEXT['api_error']}: {error}")
        except ValueError as error:
            st.error(str(error))

if st.session_state.history:
    st.divider()
    st.subheader(TEXT["history"])

    for item in st.session_state.history:
        st.write(
            f"{item['amount']:,.2f} {item['base']} = "
            f"{item['converted_amount']:,.2f} {item['quote']} "
            f"(1 {item['base']} = {item['rate']:,.4f} {item['quote']}, {item['date']})"
        )
