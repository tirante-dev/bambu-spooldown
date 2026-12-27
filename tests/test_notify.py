from spooldown import notify
from spooldown.notify import Notifier


def test_first_renewal_notice_sends_on_a_freshly_booted_host(monkeypatch) -> None:
    clock = [60.0]
    sent: list[str] = []

    def fake_send(title, body, click=None):
        sent.append(title)
        return True

    monkeypatch.setattr(notify.time, "monotonic", lambda: clock[0])
    n = Notifier("http://ntfy/topic", None)
    monkeypatch.setattr(n, "send", fake_send)

    n.token_renewal_due(80)
    assert len(sent) == 1

    clock[0] += notify.RENEWAL_REMINDER_INTERVAL_SECONDS - 1
    n.token_renewal_due(80)
    assert len(sent) == 1

    clock[0] += 1
    n.token_renewal_due(80)
    assert len(sent) == 2
