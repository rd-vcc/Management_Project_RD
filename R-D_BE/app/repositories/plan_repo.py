from sqlalchemy import text
from app.extensions import db
def upsert_plan(project_id, week, year, content, date=None):
    sql = text("""
        INSERT INTO plan (project_id, week, year, date, content)
        VALUES (:project_id, :week, :year, :date, :content)
        ON DUPLICATE KEY UPDATE
            content = VALUES(content),
            updated_at = NOW();
    """)
    db.session.execute(sql, {
        "project_id": project_id,
        "date": date,
        "content": content,
        "week": week,
        "year": year,
    })
    db.session.commit()






