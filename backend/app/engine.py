"""Deterministic healing-loop core: detect -> diagnose -> repair -> verify.
No LLM calls here; an LLM diagnosis agent can plug into diagnose() later."""
from dataclasses import dataclass, field
from enum import Enum

class AutonomyMode(str, Enum):
    FULL_AUTO = "full_auto"
    APPROVAL_GATE = "approval_gate"
    OBSERVE_ONLY = "observe_only"

@dataclass
class ServiceHealth:
    name: str
    error_rate: float          # 0..1
    p95_ms: float
    queue_depth: int = 0
    cache_hit_rate: float = 1.0

@dataclass
class Incident:
    service: str
    fault: str
    root_cause: str
    repair: str
    confidence: float
    blast_radius: str
    status: str = "detected"   # detected|awaiting_approval|repaired|observed|verified
    history: list = field(default_factory=list)

ERROR_THRESHOLD, P95_THRESHOLD_MS, QUEUE_THRESHOLD = 0.05, 800, 1000

def detect(services):
    return [s for s in services
            if s.error_rate > ERROR_THRESHOLD or s.p95_ms > P95_THRESHOLD_MS
            or s.queue_depth > QUEUE_THRESHOLD]

def diagnose(s: ServiceHealth) -> Incident:
    if s.cache_hit_rate < 0.5 and s.error_rate > ERROR_THRESHOLD:
        return Incident(s.name, "cache_stampede",
            "Cache hit rate collapsed; origin is absorbing full traffic.",
            "Enable request coalescing + stale-while-revalidate; warm hot keys.",
            0.86, "single service")
    if s.queue_depth > QUEUE_THRESHOLD:
        return Incident(s.name, "queue_backlog",
            "Consumers cannot keep up with producers.",
            "Scale consumers x2 and apply producer backpressure.",
            0.82, "service + downstream")
    if s.p95_ms > P95_THRESHOLD_MS:
        return Incident(s.name, "latency_spike",
            "p95 latency above threshold with errors still low.",
            "Shed non-critical traffic; raise timeout budget alert.",
            0.64, "single service")
    return Incident(s.name, "elevated_errors",
        "Error rate above threshold; cause not yet isolated.",
        "Roll back latest deploy and watch error rate for 5 minutes.",
        0.55, "single service")

def run_healing_loop(services, mode: AutonomyMode):
    incidents = []
    for s in detect(services):
        inc = diagnose(s)
        inc.history.append("detected"); inc.history.append("diagnosed")
        if mode is AutonomyMode.OBSERVE_ONLY:
            inc.status = "observed"
        elif mode is AutonomyMode.APPROVAL_GATE:
            inc.status = "awaiting_approval"
        else:  # full auto: apply + verify against a re-check hook in main.py
            inc.status = "repaired"; inc.history.append("repair_applied")
        incidents.append(inc)
    return incidents

def verify(inc: Incident, after: ServiceHealth) -> Incident:
    healthy = not detect([after])
    inc.status = "verified" if healthy else "repair_failed"
    inc.history.append("verified" if healthy else "verification_failed")
    return inc

def post_mortem(inc: Incident) -> str:
    return (f"# Post-mortem: {inc.fault} on {inc.service}\n\n"
            f"- Root cause: {inc.root_cause}\n- Repair: {inc.repair}\n"
            f"- Confidence: {inc.confidence:.0%} · Blast radius: {inc.blast_radius}\n"
            f"- Status: {inc.status}\n- Timeline: {' -> '.join(inc.history)}\n")
