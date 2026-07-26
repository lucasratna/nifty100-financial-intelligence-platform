import requests
import streamlit as st

from config import API_URL

TIMEOUT = 10


def api_get(endpoint, params=None):
    try:
        response = requests.get(
            f"{API_URL}{endpoint}",
            params=params,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to FastAPI backend.")
        st.stop()

    except requests.exceptions.Timeout:
        st.error("⏳ Request timed out.")
        st.stop()

    except requests.exceptions.HTTPError as e:
        st.error(f"⚠️ API Error ({response.status_code})")
        st.write(response.text)
        st.stop()

    except Exception as e:
        st.error(str(e))
        st.stop()


def api_post(endpoint):
    try:
        response = requests.post(
            f"{API_URL}{endpoint}",
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except Exception as e:
        st.error(str(e))
        st.stop()


def api_delete(endpoint):
    try:
        response = requests.delete(
            f"{API_URL}{endpoint}",
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except Exception as e:
        st.error(str(e))
        st.stop()


# Dashboard
def get_dashboard():
    return api_get("/dashboard/")


# Companies
def get_companies():
    return api_get("/companies/")


def get_company(company_id):
    return api_get(f"/companies/{company_id}")


# Analysis
def get_analysis(company_id):
    return api_get(f"/analysis/{company_id}")


# Sector
def get_sector():
    return api_get("/sectors/")


# Screener
def get_screener(**kwargs):
    return api_get("/screener/", kwargs)


# Peers
def get_peer_list():
    return api_get("/peers/")


def get_peer_compare(ids):
    return api_get(f"/peers/{','.join(ids)}")


# Portfolio
def get_portfolio():
    return api_get("/portfolio/")


# Valuation
def get_valuation(company_id):
    return api_get(f"/valuation/{company_id}")


# Documents
def get_documents():
    return api_get("/documents/")


def get_document(document_id):
    return api_get(f"/documents/{document_id}")


# AI
def get_ai(company_id):
    return api_get(f"/ai/{company_id}")


# Report
def get_report(company_id):
    return api_get(f"/report/{company_id}")


# Watchlist
def get_watchlist():
    return api_get("/watchlist/")


def add_watchlist(company_id):
    return api_post(f"/watchlist/{company_id}")


def remove_watchlist(company_id):
    return api_delete(f"/watchlist/{company_id}")

def search_company(query):
    response = requests.get(
        f"{API_URL}/search/",
        params={"q": query}
    )
    response.raise_for_status()
    return response.json()
    
def get_news(company_id):
    response = requests.get(
        f"{API_URL}/news/{company_id}"
    )
    response.raise_for_status()
    return response.json()    