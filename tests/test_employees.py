EMPLOYEE = {
    "name": "Aarav Sharma",
    "email": "aarav@example.com",
    "department": "IT",
    "salary": 45000
}

def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_create_and_get_employee(client):
    created = client.post("/api/employees", json=EMPLOYEE)
    assert created.status_code == 201
    employee_id = created.json["id"]
    fetched = client.get(f"/api/employees/{employee_id}")
    assert fetched.status_code == 200
    assert fetched.json["email"] == EMPLOYEE["email"]

def test_list_employees(client):
    client.post("/api/employees", json=EMPLOYEE)
    response = client.get("/api/employees")
    assert response.status_code == 200
    assert response.json["total"] == 1

def test_duplicate_email_rejected(client):
    client.post("/api/employees", json=EMPLOYEE)
    response = client.post("/api/employees", json=EMPLOYEE)
    assert response.status_code == 409

def test_patch_and_delete_employee(client):
    created = client.post("/api/employees", json=EMPLOYEE)
    employee_id = created.json["id"]
    updated = client.patch(
        f"/api/employees/{employee_id}",
        json={"department": "Engineering"}
    )
    assert updated.status_code == 200
    assert updated.json["department"] == "Engineering"
    deleted = client.delete(f"/api/employees/{employee_id}")
    assert deleted.status_code == 200
    assert client.get(f"/api/employees/{employee_id}").status_code == 404
