import requests
from flask import Flask, render_template, request, redirect, url_for, jsonify
import firebase_admin
from firebase_admin import credentials, auth, firestore

# --------------------------
#  FLASK INITIALIZATION
# --------------------------
app = Flask(__name__)


# --------------------------
#  FIREBASE INITIALIZATION
# --------------------------
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()


# --------------------------
#  BLOCKCHAIN INITIALIZATION
# --------------------------
from web3 import Web3
import json
import os
from dotenv import load_dotenv

load_dotenv()

GANACHE_RPC = os.getenv("GANACHE_RPC")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
print("PRIVATE_KEY:", PRIVATE_KEY)

load_dotenv()
REQUEST_TOKEN = os.getenv('REQUEST_TOKEN')
REQUEST_SECRET = os.getenv('REQUEST_SECRET')
WALLET_REQUEST_TOKEN = os.getenv('WALLET_REQUEST_TOKEN')
WALLET_REQUEST_SECRET = os.getenv('WALLET_REQUEST_SECRET')
SENDER_COMP_ID = os.getenv('SENDER_COMP_ID')

def call_carbon_credit_api(endpoint, params=None):
    url = f"https://carbon.credit/api/{endpoint}"
    headers = {
        'X-Request-Token': REQUEST_TOKEN,
        'X-Request-Secret': REQUEST_SECRET,
        'X-Wallet-Request-Token': WALLET_REQUEST_TOKEN,
        'X-Wallet-Request-Secret': WALLET_REQUEST_SECRET,
        'X-Sender-Comp-Id': SENDER_COMP_ID,
        'Content-Type': 'application/json'
    }

    response = requests.get(url, headers=headers, params=params)

    print("API STATUS:", response.status_code)
    print("API RAW TEXT:", response.text)

    if not response.text:
        return []

    try:
        data = response.json()
        print("API PARSED JSON:", data)
        return data
    except ValueError as e:
        print("JSON decode error:", e)
        print("Response content was:", response.text)
        return []
# Connect to Ganache
web3 = Web3(Web3.HTTPProvider(GANACHE_RPC))

# Load deployed contract
with open("deployed.json", "r") as f:
    deployed = json.load(f)

CONTRACT_ADDRESS = deployed["address"]
ABI = deployed["abi"]

contract = web3.eth.contract(address=CONTRACT_ADDRESS, abi=ABI)

# Owner wallet (used for minting)
owner_account = web3.eth.account.from_key(PRIVATE_KEY)

# ===============================
#          ROUTES
# ===============================

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/how_it_works')
def how_it_works():
    return render_template('how_it_works.html')


@app.route('/marketplace')
def marketplace():
    return render_template('marketplace.html')

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/dashboard')
def dashboard():
    user = {
        'name': 'Shrishti Singh',
        'credits_owned': 50,
        'total_traded': 120,
        'wallet_balance': 500,
        'transactions': [
            {'date': '2025-11-10', 'type': 'Buy', 'amount': 10},
            {'date': '2025-11-09', 'type': 'Sell', 'amount': 5},
        ]
    }
    return render_template('dashboard.html', user=user)


@app.route('/buy_credits')
def buy_credits():
    return render_template('buy_credits.html')


@app.route('/sell_credits')
def sell_credits():
    return render_template('sell_credits.html')


@app.route('/report_emission')
def report_emission():
    return render_template('report_emission.html')


@app.route('/wallet')
def wallet():
    return render_template('wallet.html')


@app.route("/api/predictions")
def api_predictions():
    sample = [
        {
            "credit_name": "EU ETS Allowance Dec 2025",
            "project_type": "Compliance – EU ETS",
            "region": "Europe",
            "predicted_price": 88.0
        },
        {
            "credit_name": "EU ETS Allowance Dec 2026",
            "project_type": "Compliance – EU ETS",
            "region": "Europe",
            "predicted_price": 92.0
        },
        {
            "credit_name": "EU ETS Allowance Dec 2027",
            "project_type": "Compliance – EU ETS",
            "region": "Europe",
            "predicted_price": 96.0
        },
        {
            "credit_name": "UK ETS 2025 Strip",
            "project_type": "Compliance – UK ETS",
            "region": "UK",
            "predicted_price": 78.0
        },
        {
            "credit_name": "California CCA 2025",
            "project_type": "Compliance – California",
            "region": "USA",
            "predicted_price": 40.0
        },
        {
            "credit_name": "RGGI Allowance 2025",
            "project_type": "Compliance – RGGI",
            "region": "USA",
            "predicted_price": 18.0
        },
        {
            "credit_name": "High‑Integrity Forest REDD+ Brazil",
            "project_type": "REDD+ Forest Conservation",
            "region": "Brazil",
            "predicted_price": 18.0
        },
        {
            "credit_name": "High‑Integrity Forest REDD+ Congo Basin",
            "project_type": "REDD+ Forest Conservation",
            "region": "Congo Basin",
            "predicted_price": 19.5
        },
        {
            "credit_name": "High‑Integrity Forest REDD+ Peru",
            "project_type": "REDD+ Forest Conservation",
            "region": "Peru",
            "predicted_price": 17.5
        },
        {
            "credit_name": "Community Forestry – Nepal Himalaya",
            "project_type": "Community Forestry",
            "region": "Nepal",
            "predicted_price": 14.0
        },
        {
            "credit_name": "Afforestation – India Degraded Lands",
            "project_type": "Afforestation / Reforestation",
            "region": "India",
            "predicted_price": 13.5
        },
        {
            "credit_name": "Afforestation – Eastern Europe",
            "project_type": "Afforestation / Reforestation",
            "region": "Europe",
            "predicted_price": 14.5
        },
        {
            "credit_name": "Solar Gujarat 2030",
            "project_type": "Solar Renewable Energy",
            "region": "India",
            "predicted_price": 24.0
        },
        {
            "credit_name": "Solar Rajasthan Industrial Park",
            "project_type": "Solar Renewable Energy",
            "region": "India",
            "predicted_price": 21.0
        },
        {
            "credit_name": "Solar Rooftop – Bengaluru IT Parks",
            "project_type": "Solar Rooftop",
            "region": "India",
            "predicted_price": 19.0
        },
        {
            "credit_name": "Solar Farm – Texas 500MW",
            "project_type": "Solar Utility‑Scale",
            "region": "USA",
            "predicted_price": 20.0
        },
        {
            "credit_name": "Offshore Wind North Sea Cluster",
            "project_type": "Offshore Wind",
            "region": "UK / Europe",
            "predicted_price": 26.0
        },
        {
            "credit_name": "Onshore Wind Rajasthan 2029",
            "project_type": "Wind Renewable Energy",
            "region": "India",
            "predicted_price": 15.0
        },
        {
            "credit_name": "Onshore Wind – Brazil Northeast",
            "project_type": "Wind Renewable Energy",
            "region": "Brazil",
            "predicted_price": 16.0
        },
        {
            "credit_name": "Hydro Run‑of‑River – Himalaya",
            "project_type": "Small Hydro",
            "region": "India / Nepal",
            "predicted_price": 14.0
        },
        {
            "credit_name": "Biomass Power – Sugarcane Residue",
            "project_type": "Biomass Energy",
            "region": "India",
            "predicted_price": 13.0
        },
        {
            "credit_name": "Landfill Gas Capture – Latin America",
            "project_type": "Methane Capture",
            "region": "Latin America",
            "predicted_price": 11.0
        },
        {
            "credit_name": "MSW Waste‑to‑Energy – Europe",
            "project_type": "Waste to Energy",
            "region": "Europe",
            "predicted_price": 16.0
        },
        {
            "credit_name": "Cookstove Program – Kenya Rural",
            "project_type": "Efficient Cookstoves",
            "region": "Kenya",
            "predicted_price": 12.0
        },
        {
            "credit_name": "Cookstove Program – Rwanda Schools",
            "project_type": "Efficient Cookstoves",
            "region": "Rwanda",
            "predicted_price": 11.5
        },
        {
            "credit_name": "Clean Cooking – India Ujjwala Extension",
            "project_type": "Clean Cooking",
            "region": "India",
            "predicted_price": 10.5
        },
        {
            "credit_name": "Biogas Digesters – Vietnam Households",
            "project_type": "Biogas",
            "region": "Vietnam",
            "predicted_price": 10.0
        },
        {
            "credit_name": "Blue Carbon Mangrove – Indonesia",
            "project_type": "Blue Carbon – Mangroves",
            "region": "Indonesia",
            "predicted_price": 22.0
        },
        {
            "credit_name": "Blue Carbon Seagrass – Philippines",
            "project_type": "Blue Carbon – Seagrass",
            "region": "Philippines",
            "predicted_price": 20.5
        },
        {
            "credit_name": "Blue Carbon Mangrove – West Africa",
            "project_type": "Blue Carbon – Mangroves",
            "region": "West Africa",
            "predicted_price": 21.0
        },
        {
            "credit_name": "Soil Carbon – Regenerative Ag Australia",
            "project_type": "Soil Carbon",
            "region": "Australia",
            "predicted_price": 18.0
        },
        {
            "credit_name": "Soil Carbon – US Midwest Farmers",
            "project_type": "Soil Carbon",
            "region": "USA",
            "predicted_price": 17.0
        },
        {
            "credit_name": "Rice Methane Reduction – India",
            "project_type": "Agriculture Methane",
            "region": "India",
            "predicted_price": 13.0
        },
        {
            "credit_name": "Rice Methane Reduction – Vietnam Delta",
            "project_type": "Agriculture Methane",
            "region": "Vietnam",
            "predicted_price": 12.5
        },
        {
            "credit_name": "Biochar Removal – EU Agriculture",
            "project_type": "Biochar CDR",
            "region": "Europe",
            "predicted_price": 180.0
        },
        {
            "credit_name": "Biochar Removal – India Smallholders",
            "project_type": "Biochar CDR",
            "region": "India",
            "predicted_price": 140.0
        },
        {
            "credit_name": "Biochar Removal – US Forestry Residue",
            "project_type": "Biochar CDR",
            "region": "USA",
            "predicted_price": 190.0
        },
        {
            "credit_name": "Direct Air Capture 2030 Strip – US",
            "project_type": "DAC CDR",
            "region": "USA",
            "predicted_price": 450.0
        },
        {
            "credit_name": "Direct Air Capture 2032 Strip – Europe",
            "project_type": "DAC CDR",
            "region": "Europe",
            "predicted_price": 430.0
        },
        {
            "credit_name": "BECCS Pilot – North Sea",
            "project_type": "BECCS CDR",
            "region": "UK / Europe",
            "predicted_price": 220.0
        },
        {
            "credit_name": "Enhanced Weathering – Basalt Spreading",
            "project_type": "Enhanced Weathering",
            "region": "Global",
            "predicted_price": 160.0
        },
        {
            "credit_name": "Urban Tree Planting – EU Cities",
            "project_type": "Urban Forestry",
            "region": "Europe",
            "predicted_price": 16.0
        },
        {
            "credit_name": "Urban Tree Planting – Indian Smart Cities",
            "project_type": "Urban Forestry",
            "region": "India",
            "predicted_price": 14.0
        },
        {
            "credit_name": "EV Fleet Transition – Logistics India",
            "project_type": "Transport Electrification",
            "region": "India",
            "predicted_price": 12.0
        },
        {
            "credit_name": "EV Bus Fleet – Latin America",
            "project_type": "Transport Electrification",
            "region": "Latin America",
            "predicted_price": 13.5
        },
        {
            "credit_name": "Industrial Energy Efficiency – Cement EU",
            "project_type": "Energy Efficiency",
            "region": "Europe",
            "predicted_price": 15.5
        },
        {
            "credit_name": "Industrial Energy Efficiency – Steel India",
            "project_type": "Energy Efficiency",
            "region": "India",
            "predicted_price": 14.5
        },
        {
            "credit_name": "Data Center Renewable PPA – APAC",
            "project_type": "Renewable PPA",
            "region": "APAC",
            "predicted_price": 19.0
        },
        {
            "credit_name": "Green Hydrogen Pilot – EU",
            "project_type": "Green Hydrogen",
            "region": "Europe",
            "predicted_price": 210.0
        }
    ]
    return jsonify(sample)

@app.route("/predictions")
def predictions_page():
    try:
        response = requests.get("http://localhost:5001/api/predictions")
        predictions_data = response.json()
        print("PREDICTIONS DATA IN ROUTE:", predictions_data)
    except Exception as e:
        print("Error in predictions_page:", e)
        predictions_data = []

    return render_template("predictions.html", predictions=predictions_data)

@app.route("/chatbot")
def chatbot_page():
    return render_template("chatbot.html")


#        ADMIN DASHBOARD
# ===============================

@app.route("/admin")
def admin_dashboard():
    try:
        users = []
        for user in auth.list_users().iterate_all():
            users.append({
                "email": user.email,
                "uid": user.uid
            })

        stats = {
            "total_users": len(users),
            "verified_credits": 120,
            "pending_verifications": 5
        }

        return render_template("admin.html", users=users, **stats)

    except Exception as e:
        return f"Error loading admin dashboard: {e}", 500


@app.route("/delete_user/<uid>", methods=["POST"])
def delete_user(uid):
    try:
        auth.delete_user(uid)
        return redirect(url_for("admin_dashboard"))
    except Exception as e:
        return f"Error deleting user: {e}", 500


# ===============================
#        BLOCKCHAIN ROUTES
# ===============================

# ----------- GET BALANCE -----------

@app.route("/token/balance", methods=["POST"])
def get_balance():
    data = request.json
    address = data.get("address")

    balance = contract.functions.balanceOf(address).call()
    balance = balance / (10**18)

    return jsonify({"balance": balance})


# ----------- MINT TOKENS -----------

@app.route("/token/mint", methods=["POST"])
def mint_tokens():
    data = request.json
    to_address = data.get("address")
    amount = float(data.get("amount"))

    amount_wei = int(amount * 10**18)

    tx = contract.functions.mint(to_address, amount_wei).build_transaction({
        "from": owner_account.address,
        "nonce": web3.eth.get_transaction_count(owner_account.address),
        "gas": 300000
    })

    signed_tx = web3.eth.account.sign_transaction(tx, private_key=PRIVATE_KEY)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return jsonify({"tx_hash": tx_hash.hex()})


# ----------- TRANSFER TOKENS -----------

@app.route("/token/transfer", methods=["POST"])
def transfer_tokens():
    data = request.json
    from_private_key = data.get("private_key")
    to_address = data.get("to")
    amount = float(data.get("amount"))

    from_account = web3.eth.account.from_key(from_private_key)
    amount_wei = int(amount * 10**18)

    tx = contract.functions.transfer(to_address, amount_wei).build_transaction({
        "from": from_account.address,
        "nonce": web3.eth.get_transaction_count(from_account.address),
        "gas": 300000
    })

    signed_tx = web3.eth.account.sign_transaction(tx, private_key=from_private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return jsonify({"tx_hash": tx_hash.hex()})


# ----------- BURN TOKENS -----------

@app.route("/token/burn", methods=["POST"])
def burn_tokens():
    data = request.json
    private_key = data.get("private_key")
    amount = float(data.get("amount"))

    account = web3.eth.account.from_key(private_key)
    amount_wei = int(amount * 10**18)

    tx = contract.functions.burn(amount_wei).build_transaction({
        "from": account.address,
        "nonce": web3.eth.get_transaction_count(account.address),
        "gas": 300000
    })

    signed_tx = web3.eth.account.sign_transaction(tx, private_key=private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return jsonify({"tx_hash": tx_hash.hex()})


# ===============================
#        MAIN RUN
# ===============================

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5001)
