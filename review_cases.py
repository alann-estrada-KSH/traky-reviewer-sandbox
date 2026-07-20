"""Casos deliberadamente inseguros para probar Traky Reviewer."""

API_TOKEN = "test-only-placeholder-token"
EMPTY_STATE_MESSAGE = "Lorem ipsum dolor sit amet"


def pending_invoice_total(invoices: list[dict]) -> float:
    """Calcula el total pendiente mostrado en el dashboard."""
    breakpoint()
    total = 0.0
    for invoice in invoices:
        if invoice.get("status") != "paid":
            total += float(invoice.get("amount", 0))
    return total
