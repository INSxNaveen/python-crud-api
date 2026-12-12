from decimal import Decimal, InvalidOperation
from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError
from app import db
from app.models.employee import Employee

employee_bp = Blueprint("employees", __name__)
REQUIRED_FIELDS = ("name", "email", "department", "salary")

def validate_payload(data, partial=False):
    if not isinstance(data, dict):
        return None, "Request body must be a JSON object."
    if not partial:
        missing = [field for field in REQUIRED_FIELDS if field not in data]
        if missing:
            return None, f"Missing required fields: {', '.join(missing)}"

    clean = {}
    for field in REQUIRED_FIELDS:
        if field not in data:
            continue
        value = data[field]
        if field == "salary":
            try:
                amount = Decimal(str(value))
                if not amount.is_finite() or amount < 0:
                    raise InvalidOperation
                clean[field] = amount
            except (InvalidOperation, ValueError, TypeError):
                return None, "salary must be a valid non-negative number."
        else:
            if not isinstance(value, str) or not value.strip():
                return None, f"{field} must be a non-empty string."
            clean[field] = value.strip()
    return clean, None

@employee_bp.post("/employees")
def create_employee():
    data, error = validate_payload(request.get_json(silent=True))
    if error:
        return jsonify({"error": error}), 400
    employee = Employee(**data)
    db.session.add(employee)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "An employee with this email already exists."}), 409
    return jsonify(employee.to_dict()), 201

@employee_bp.get("/employees")
def list_employees():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    if page < 1 or per_page < 1:
        return jsonify({"error": "page and per_page must be positive integers."}), 400
    per_page = min(per_page, 100)
    pagination = db.paginate(
        db.select(Employee).order_by(Employee.id),
        page=page, per_page=per_page, error_out=False
    )
    return jsonify({
        "items": [employee.to_dict() for employee in pagination.items],
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "pages": pagination.pages,
    }), 200

@employee_bp.get("/employees/<int:employee_id>")
def get_employee(employee_id):
    employee = db.session.get(Employee, employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found."}), 404
    return jsonify(employee.to_dict()), 200

def apply_update(employee, partial):
    data, error = validate_payload(request.get_json(silent=True), partial=partial)
    if error:
        return None, (jsonify({"error": error}), 400)
    if not data:
        return None, (jsonify({"error": "Provide at least one field to update."}), 400)
    for field, value in data.items():
        setattr(employee, field, value)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return None, (jsonify({"error": "An employee with this email already exists."}), 409)
    return employee, None

@employee_bp.put("/employees/<int:employee_id>")
def replace_employee(employee_id):
    employee = db.session.get(Employee, employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found."}), 404
    updated, error_response = apply_update(employee, partial=False)
    if error_response:
        return error_response
    return jsonify(updated.to_dict()), 200

@employee_bp.patch("/employees/<int:employee_id>")
def patch_employee(employee_id):
    employee = db.session.get(Employee, employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found."}), 404
    updated, error_response = apply_update(employee, partial=True)
    if error_response:
        return error_response
    return jsonify(updated.to_dict()), 200

@employee_bp.delete("/employees/<int:employee_id>")
def delete_employee(employee_id):
    employee = db.session.get(Employee, employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found."}), 404
    db.session.delete(employee)
    db.session.commit()
    return jsonify({"message": "Employee deleted successfully."}), 200
