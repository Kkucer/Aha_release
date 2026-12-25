"""Compatibility adapter for the Mac 3.2.9 (40) Feishu review API."""

from . import feishu_actions as policy
from . import _judgment_v329 as original


def __getattr__(name):
    return getattr(original, name)


original.reminder_prompts.INBOX += policy.INBOX_RULES
_candidates = original._local_candidates


def _local_candidates(batch, stamp, items, history):
    # Local fallback otherwise interprets past verbs in distribution notices as requests.
    # Keep full evidence available to the model, reconciliation and source viewer.
    rows = [
        row if row.get('is_owner') or row.get('reply_item') or row.get('reply_to')
        else dict(row, text=policy.focused(row['text']))
        for row in batch
    ]
    return _candidates(rows, stamp, items, history)


original._local_candidates = _local_candidates


def review(root, batch, stamp, items, history, *, use_model=False, required_profile=None):
    changes, method = original.review(
        root, batch, stamp, items, history,
        use_model=use_model, required_profile=required_profile,
    )
    return policy.validate(changes, batch), method
