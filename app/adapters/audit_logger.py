# app/adapters/audit_logger.py
from datetime import datetime
from typing import List, Dict

class AuditLogger:
    def __init__(self):
        self.events: List[Dict] = []

    def log(self, actor: str, action: str, resource: str, details: dict):
        ev = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "actor": actor,
            "action": action,
            "resource": resource,
            "details": details
        }
        self.events.append(ev)
        # Para demo: imprimir en consola
        print("[AUDIT]", ev)