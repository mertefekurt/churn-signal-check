from __future__ import annotations

from churn_signal_check.models import Rule

PROJECT_NAME = 'churn-signal-check'
SUMMARY = 'Check churn risk notes for owner, reason, and follow-up gaps.'
SAMPLE_RISK = 'account acme reason unknown owner none followup missing'
SAMPLE_CLEAN = 'account acme reason pricing owner csm followup 2026-07-10'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='unknown-reason',
        severity='high',
        pattern='reason\\s+(unknown|none|missing)',
        message='churn reason missing',
        recommendation='capture churn driver',
    ),
    Rule(
        code='missing-owner',
        severity='medium',
        pattern='owner\\s+(none|missing|unknown)',
        message='owner missing',
        recommendation='assign CSM or account owner',
    ),
    Rule(
        code='missing-followup',
        severity='low',
        pattern='followup\\s+(missing|none|unknown)',
        message='follow-up missing',
        recommendation='schedule next action',
    ),
)
