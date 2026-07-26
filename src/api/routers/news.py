from fastapi import APIRouter

router = APIRouter(
    prefix="/news",
    tags=["News"]
)

@router.get("/{company_id}")
def company_news(company_id: str):

    return [
        {
            "title": f"{company_id} announces quarterly results",
            "source": "Moneycontrol",
            "date": "2026-07-25",
            "sentiment": "Positive",
            "url": "https://www.moneycontrol.com"
        },
        {
            "title": f"Analysts remain bullish on {company_id}",
            "source": "Economic Times",
            "date": "2026-07-24",
            "sentiment": "Positive",
            "url": "https://economictimes.indiatimes.com"
        },
        {
            "title": f"{company_id} expands business operations",
            "source": "Business Standard",
            "date": "2026-07-22",
            "sentiment": "Neutral",
            "url": "https://www.business-standard.com"
        }
    ]