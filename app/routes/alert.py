from flask import Blueprint, jsonify, request
from app.models import Project, Payment, Alert
from app import db
from datetime import date, timedelta

alert_bp = Blueprint('alerts', __name__)

@alert_bp.route('/generate-alert')
def generate_alerts():
    today = date.today()
    upcoming = today + timedelta(days=2)

    # 🔹 Deadline Near
    near_projects = Project.query.filter(Project.deadline <= upcoming, Project.deadline >= today).all()
    for p in near_projects:
        msg = f"Deadline near for project: {p.title}"
        save_alert(msg, "warning")

    # 🔹 Deadline Missed
    missed_projects = Project.query.filter(Project.deadline < today).all()
    for p in missed_projects:
        msg = f"Deadline missed for project: {p.title}"
        save_alert(msg, "danger")

    # 🔹 Payment Pending
    pending_payments = Payment.query.filter_by(status="pending").all()
    for pay in pending_payments:
        msg = f"Payment pending for project ID: {pay.project_id}"
        save_alert(msg, "info")

    return "Alerts Generated"


@alert_bp.route('/seed-one-alert')
def seed_one_alert():
    save_alert("Manual test alert", "info")
    return "One alert created"


@alert_bp.route('/')
def get_alerts():
    alerts = Alert.query.filter_by(is_read=False).order_by(Alert.created_at.desc()).all()
    payload = []
    for a in alerts:
        payload.append(
            {
                "id": a.id,
                "message": a.message,
                "type": a.type,
                "is_read": a.is_read,
                "created_at": a.created_at.isoformat() if a.created_at else None,
            }
        )
    return jsonify({"count": len(payload), "alerts": payload})


@alert_bp.route('/update-read-status', methods=['PUT'])
def update_alert_read_status():
    data = request.get_json(silent=True) or {}
    alert_id = data.get("id")
    is_read = data.get("is_read")

    if alert_id is None or is_read is None:
        return jsonify({"error": "id and is_read are required"}), 400

    alert = db.session.get(Alert, alert_id)
    if not alert:
        return jsonify({"error": "Alert not found"}), 404

    alert.is_read = bool(is_read)
    db.session.commit()

    return jsonify(
        {
            "message": "Alert updated",
            "alert": {
                "id": alert.id,
                "is_read": alert.is_read,
            },
        }
    )


def save_alert(message, alert_type):
    alert = Alert(message=message, type=alert_type)
    db.session.add(alert)
    db.session.commit()