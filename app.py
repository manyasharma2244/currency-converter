from currency_api import get_conversion_rate
import streamlit as st
import requests
import time

# --- Configuration & Styling ---
st.set_page_config(
    page_title="Global Currency Converter",
    page_icon="💱",
    layout="centered"
)

# Custom CSS to polish the UI
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        height: 50px;
    }
    .result-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .big-rate {
        font-size: 2.5rem;
        font-weight: bold;
        color: #31333F;
    }
    .small-text {
        color: #666;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- Core Logic ---
@st.cache_data(ttl=3600) # Cache data for 1 hour to save API calls
def get_conversion_rate(from_currency, to_currency):
    """Fetches the conversion rate. Returns float or None on error."""
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency.upper()}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if to_currency.upper() in data["rates"]:
            return data["rates"][to_currency.upper()], data["date"]
        else:
            return None, None
            
    except requests.exceptions.RequestException as e:
        return None, None

# --- Data: Common Currencies List ---
CURRENCIES = {
    "USD": "United States Dollar",
    "EUR": "Euro",
    "GBP": "British Pound Sterling",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar",
    "CAD": "Canadian Dollar",
    "CHF": "Swiss Franc",
    "CNY": "Chinese Yuan",
    "HKD": "Hong Kong Dollar",
    "NZD": "New Zealand Dollar",
    "INR": "Indian Rupee",
    "SGD": "Singapore Dollar",
    "KRW": "South Korean Won",
    "MXN": "Mexican Peso",
    "BRL": "Brazilian Real",
    "RUB": "Russian Ruble",
    "ZAR": "South African Rand",
    "TRY": "Turkish Lira",
    "SEK": "Swedish Krona",
    "NOK": "Norwegian Krone"
}

CURRENCY_LIST = sorted(list(CURRENCIES.keys()))

# --- UI Layout ---
st.title("💱 Currency Converter")
st.markdown("Real-time exchange rates at your fingertips.")

with st.container():
    # Input Section
    col1, col2 = st.columns([1, 2])
    
    with col1:
        amount = st.number_input("Amount", min_value=0.01, value=1.00, step=1.00, format="%.2f")
    
    with col2:
        from_currency = st.selectbox(
            "From", 
            CURRENCY_LIST, 
            index=CURRENCY_LIST.index("USD"),
            format_func=lambda x: f"{x} - {CURRENCIES[x]}"
        )

    to_currency = st.selectbox(
        "To", 
        CURRENCY_LIST, 
        index=CURRENCY_LIST.index("EUR"),
        format_func=lambda x: f"{x} - {CURRENCIES[x]}"
    )

    # Convert Button
    if st.button("Convert Now"):
        if from_currency == to_currency:
            st.warning("Source and Target currencies are the same.")
        else:
            with st.spinner("Fetching latest rates..."):
                # Simulate a tiny delay for UX feel
                time.sleep(0.3) 
                rate, last_updated = get_conversion_rate(from_currency, to_currency)
            
            if rate:
                converted_amount = amount * rate
                
                # --- FIX IS HERE: Use triple quotes for multiline f-strings containing HTML ---
                st.markdown(f"""
                <div class="result-card">
                    <div class="small-text">{amount} {CURRENCIES[from_currency]} =</div>
                    <div class="big-rate">{converted_amount:,.2f} {to_currency}</div>
                    <div class="small-text">1 {from_currency} = {rate} {to_currency}</div>
                    <br>
                    <div style="font-size: 0.8rem; color: #888;">Last updated: {last_updated}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Add a metric for quick visual comparison
                st.divider()
                c1, c2, c3 = st.columns(3)
                c1.metric(label=f"10 {from_currency}", value=f"{(10*rate):.2f} {to_currency}")
                c2.metric(label=f"100 {from_currency}", value=f"{(100*rate):.2f} {to_currency}")
                c3.metric(label=f"1000 {from_currency}", value=f"{(1000*rate):.2f} {to_currency}")

            else:
                st.error("⚠️ Error fetching conversion rates. Please check your internet connection.")

# Footer
st.markdown("---")
st.caption("Data provided by exchangerate-api.com")