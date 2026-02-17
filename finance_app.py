import streamlit as st
from groq import Groq
import requests
import yfinance as yf
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

country_currency = {
    "Japan":"JPY",
    "India":"INR",
    "USA":"USD",
    "UK":"GBP",
    "China":"CNY",
    "South Korea":"KRW"
}

stock_index = {
    "Japan":"^N225",
    "India":"^NSEI",
    "USA":"^GSPC",
    "UK":"^FTSE"
}

def get_exchange(curr):
    key=os.getenv("EXCHANGE_API_KEY")
    url=f"https://v6.exchangerate-api.com/v6/{key}/latest/{curr}"
    data=requests.get(url).json()["conversion_rates"]
    return f"USD:{data['USD']} INR:{data['INR']} GBP:{data['GBP']} EUR:{data['EUR']}"

def get_index(country):
    ticker=yf.Ticker(stock_index[country])
    return ticker.history(period="1d")["Close"].iloc[-1]

def finance_agent(country):

    if country not in country_currency:
        return "Country not supported. Try: Japan, India, USA, UK, China, South Korea"

    curr = country_currency[country]
    exchange = get_exchange(curr)
    index = get_index(country)

    prompt = f"""
Country: {country}
Currency: {curr}
Exchange rates: {exchange}
Stock index value: {index}

Explain clearly and list stock exchange name.
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"user","content":prompt}]
    )

    return completion.choices[0].message.content


st.title("Country Finance Agent (Groq) 📊")

country=st.text_input("Enter country")

if st.button("Get Details"):
    st.write(finance_agent(country))
