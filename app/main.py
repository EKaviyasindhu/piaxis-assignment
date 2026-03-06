from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import SessionLocal
from sqlalchemy import text
from app.schemas import SuggestRequest

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message" : "Piaxis API Running"}

#List All Details
@app.get("/details")
def get_details():
    try:
        db = SessionLocal()

        query = text("""SELECT id,title,category FROM details""")
        result = db.execute(query)
        rows = result.fetchall()
        db.close()
        
        details = []
        for row in rows:
            details.append({
                "id":row[0],
                "title":row[1],
                "category":row[2]
            })
        
        return details
    except Exception as e:
        return {"error":str(e)}

#Search API
@app.get("/details/search")
def search_details(q: str):
    try:
        db = SessionLocal()

        query = text("""
        SELECT id, title, category
        FROM details
        WHERE title ILIKE :search
        OR COALESCE(tags,'') ILIKE :search
        OR COALESCE(description,'') ILIKE :search
        """)

        result = db.execute(query, {"search": f"%{q}%"})

        rows = result.fetchall()

        db.close()

        results = []

        for row in rows:
            results.append({
                "id": row[0],
                "title": row[1],
                "category": row[2]
            })

        return results
    except Exception as e:
        return {"error":str(e)}
    
#Suggest Detail Based on rules
@app.post("/suggest-detail")
def suggest_detail(request: SuggestRequest):

    try:
        db = SessionLocal()

        query = text("""
            SELECT d.title, d.description
            FROM detail_usage_rules r
            JOIN details d ON r.detail_id = d.id
            WHERE r.host_element = :host
            AND r.adjacent_element = :adjacent
            AND r.exposure = :exposure
        """)

        result = db.execute(query, {
            "host": request.host_element,
            "adjacent": request.adjacent_element,
            "exposure": request.exposure
        })

        row = result.fetchone()

        db.close()

        if row:
            return {
                "suggested_detail": row[0],
                "explanation": "Matched based on host element, adjacent element and exposure"
            }

        return {"message": "No matching detail found"}
    
    except Exception as e:
        return {"error":str(e)}