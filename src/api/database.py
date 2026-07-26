from pathlib import Path
import sqlite3
from fastapi import HTTPException

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Database path
DB_PATH = BASE_DIR / "nifty100.db"


def get_connection():
    """
    Create and return a SQLite connection.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection failed: {e}"
        )


def execute_query(query, params=()):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(query, params)
        rows = cur.fetchall()
        return [dict(row) for row in rows]
    except sqlite3.Error as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    finally:
        conn.close()


def execute_one(query, params=()):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(query, params)
        row = cur.fetchone()
        return dict(row) if row else None
    except sqlite3.Error as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    finally:
        conn.close()


def execute_commit(query, params=()):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(query, params)
        conn.commit()
        return cur.rowcount
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    finally:
        conn.close()