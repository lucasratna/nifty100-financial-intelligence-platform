from fastapi import FastAPI


from src.api.routers import (
    health,
    companies,
    analysis,
    dashboard,
    screener,
    sectors,
    peers,
    portfolio,
    valuation,
    documents,
    search,
    ai,
    report,
    watchlist,
    news,
)

app = FastAPI(
    title="Nifty100 Financial Intelligence Platform",
    version="1.0.0",
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(companies.router, prefix="/api/v1")
app.include_router(analysis.router, prefix="/api/v1")
app.include_router(dashboard.router, prefix="/api/v1")
app.include_router(screener.router, prefix="/api/v1")
app.include_router(sectors.router, prefix="/api/v1")
app.include_router(peers.router, prefix="/api/v1")
app.include_router(portfolio.router, prefix="/api/v1")
app.include_router(valuation.router, prefix="/api/v1")
app.include_router(documents.router, prefix="/api/v1")
app.include_router(search.router, prefix="/api/v1")
app.include_router(ai.router, prefix="/api/v1")
app.include_router(report.router,prefix="/api/v1")
app.include_router(watchlist.router, prefix="/api/v1")
app.include_router(news.router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "project": "Nifty100 Financial Intelligence Platform",
        "status": "Running",
        "version": "1.0.0",
        "docs": "/docs",
    }