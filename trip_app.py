import streamlit as st
from groq import Groq
import requests
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# -------- TOOLS --------
def get_weather(city):
    key = os.getenv("WEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"
    data = requests.get(url).json()
    return f"{data['main']['temp']}°C, {data['weather'][0]['description']}"

def get_flights(city):
    return f"Flights from Bangalore to {city}: ₹28,000 Air India | ₹31,500 Singapore Airlines"

def get_hotels(city):
    return f"Hotels in {city}: Sakura Inn ₹3500/night | City Hotel ₹5200/night"

# -------- AGENT --------
def trip_agent(prompt):

    city = prompt.split("to")[-1].strip()

    weather = get_weather(city)
    flights = get_flights(city)
    hotels = get_hotels(city)

    final_prompt = f"""
You are an AI travel planner.

Destination: {city}
Weather: {weather}
Flights: {flights}
Hotels: {hotels}

Generate:
1 paragraph about cultural & historical significance
suggest travel dates
3 day itinerary
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"user","content":final_prompt}]
    )

    return completion.choices[0].message.content


# -------- UI --------
st.title("AI Trip Planner (Groq) ✈️")

query = st.text_input("Example: Plan a 3 day trip to Tokyo")

if st.button("Plan Trip"):
    st.write(trip_agent(query))
