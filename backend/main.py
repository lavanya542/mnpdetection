from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow React running on localhost
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# MOBILE NUMBER PORTABILITY (MNP) DETECTION
# ---------------------------------------------------------

# Circle / State Mapping
circle_data = {
    "98": "Delhi", "97": "Rajasthan", "96": "Gujarat", "95": "UP East",
    "94": "Tamil Nadu", "93": "Maharashtra", "92": "Mumbai", "91": "Kerala",
    "90": "Karnataka", "89": "West Bengal", "88": "Bihar", "87": "North East",
    "86": "Assam", "85": "Odisha", "84": "Andhra Pradesh", "83": "Kolkata",
    "82": "Madhya Pradesh", "81": "Chhattisgarh", "80": "Karnataka",

    "79": "Tamil Nadu", "78": "Jharkhand", "77": "UP West", "76": "Haryana",
    "75": "Madhya Pradesh", "74": "Himachal Pradesh", "73": "Punjab",
    "72": "Maharashtra", "71": "Orissa", "70": "Gujarat",

    "99": "Andhra Pradesh", "63": "Unknown"
}

# Default Network (Unported Numbers)
default_network = {
    "98": "Airtel", "97": "Jio", "96": "VI", "95": "Airtel",
    "94": "BSNL", "93": "Jio", "92": "Airtel", "91": "Airtel",
    "90": "BSNL", "89": "Jio", "88": "VI", "87": "Airtel",
    "86": "BSNL", "85": "Jio", "84": "Airtel", "83": "VI",
    "82": "Jio", "81": "Airtel", "80": "Airtel",

    "79": "VI", "78": "BSNL", "77": "Jio", "76": "Airtel",
    "75": "VI", "74": "BSNL", "73": "Airtel", "72": "Jio",
    "71": "BSNL", "70": "Airtel",

    "99": "Jio", "63": "Unknown"
}

# Ported Numbers Database (Prefix → Past, Present Network)
ported_numbers = {
    "98": ["VI", "Airtel"],
    "97": ["Airtel", "Jio"],
    "96": ["Airtel", "VI"],
    "95": ["Jio", "Airtel"],
    "93": ["VI", "Jio"],
    "92": ["VI", "Airtel"],
    "90": ["Jio", "BSNL"],
    "89": ["Airtel", "Jio"],
    "88": ["Jio", "VI"],
    "84": ["BSNL", "Airtel"],
    "80": ["Jio", "Airtel"],
    "79": ["Airtel", "VI"],
    "76": ["Jio", "Airtel"],
    "75": ["Airtel", "VI"],
    "73": ["VI", "Airtel"],
    "72": ["Airtel", "Jio"],
    "71": ["Jio", "BSNL"],
    "99": ["VI", "Jio"]
}


def mnp_detection(prefix):

    circle = circle_data.get(prefix, "Unknown")

    # 1️⃣ PORTED NUMBER CHECK
    if prefix in ported_numbers:
        past, present = ported_numbers[prefix]
        return {
            "status": "Ported",
            "past_network": past,
            "present_network": present,
            "circle": circle
        }

    # 2️⃣ UNPORTED NUMBER CHECK
    elif prefix in default_network:
        return {
            "status": "Unported",
            "current_network": default_network[prefix],
            "circle": circle
        }

    # 3️⃣ PREFIX NOT FOUND
    else:
        return {
            "status": "Unknown",
            "current_network": "Unknown Network",
            "circle": "Unknown Circle"
        }


# -------- API ENDPOINT --------
@app.get("/mnp")
def check_mnp(prefix: str):
    return mnp_detection(prefix)
