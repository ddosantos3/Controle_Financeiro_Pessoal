from datetime import date, timedelta


def test_dashboard_overview(client):
    category_resp = client.post(
        "/categories",
        json={"name": "Alimentacao", "type": "expense", "color": "#00F668"},
    )
    assert category_resp.status_code == 200
    category_id = category_resp.json()["id"]

    today = date.today()
    client.post(
        "/entries",
        json={
            "description": "Salario",
            "amount": 5000,
            "entry_type": "income",
            "category_id": None,
            "sub_type": None,
            "fixed_or_variable": "fixed",
            "status": "received",
            "competence_date": today.isoformat(),
            "due_date": None,
            "settled_date": today.isoformat(),
            "notes": None,
        },
    )
    client.post(
        "/entries",
        json={
            "description": "Supermercado",
            "amount": 800,
            "entry_type": "expense",
            "category_id": category_id,
            "sub_type": None,
            "fixed_or_variable": "variable",
            "status": "paid",
            "competence_date": today.isoformat(),
            "due_date": None,
            "settled_date": today.isoformat(),
            "notes": None,
        },
    )
    client.post(
        "/entries",
        json={
            "description": "Conta de energia",
            "amount": 300,
            "entry_type": "payable",
            "category_id": category_id,
            "sub_type": None,
            "fixed_or_variable": "fixed",
            "status": "pending",
            "competence_date": today.isoformat(),
            "due_date": (today + timedelta(days=5)).isoformat(),
            "settled_date": None,
            "notes": None,
        },
    )

    client.post(
        "/goals",
        json={
            "title": "Reserva",
            "target_amount": 2000,
            "current_amount": 500,
            "start_date": today.isoformat(),
            "end_date": None,
            "status": "active",
        },
    )

    resp = client.get("/dashboard")
    assert resp.status_code == 200
    payload = resp.json()
    assert payload["overview"]["total_income"] == 5000
    assert payload["overview"]["total_expense"] == 800
    assert payload["overview"]["total_payable"] == 300
    assert payload["overview"]["savings_progress"] == 0.25
