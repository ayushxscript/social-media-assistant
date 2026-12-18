import json

from app.database.connection import SessionLocal
from app.database.models import History


def save_history(module, input_data, output_data):
    """Save one request and its result. Returns the new row id."""
    session = SessionLocal()
    try:
        row = History(
            module=module,
            input_data=json.dumps(input_data),
            output_data=json.dumps(output_data),
        )
        session.add(row)
        session.commit()
        return row.id
    finally:
        session.close()


def get_history(module=None, limit=50):
    """Return the latest saved items, newest first."""
    session = SessionLocal()
    try:
        query = session.query(History)
        if module:
            query = query.filter(History.module == module)
        rows = query.order_by(History.id.desc()).limit(limit).all()
        return [
            {
                "id": row.id,
                "module": row.module,
                "created_at": row.created_at.isoformat(),
                "input": json.loads(row.input_data),
                "output": json.loads(row.output_data),
            }
            for row in rows
        ]
    finally:
        session.close()