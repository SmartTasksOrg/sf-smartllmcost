"""Does this match what you're seeing?  —  sf-smartllmcost symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartllmcost.pricing as pr

def check_symptom_spend_is_attributable_per_call():
    """SYMPTOM: a surprise bill you cannot attribute to calls."""
    snap = pr.load_pricing()
    cost = pr.token_cost("openai:gpt-4o", 100_000, 20_000, snapshot=snap)
    assert isinstance(cost, (int, float)) and cost > 0
    return cost

def check_symptom_endpoints_can_be_compared():
    """SYMPTOM: no way to compare one endpoint's cost against another."""
    snap = pr.load_pricing()
    api  = pr.token_cost("openai:gpt-4o", 100_000, 20_000, snapshot=snap)
    self = pr.token_cost("self-hosted", 100_000, 20_000, snapshot=snap)
    assert api > self
    return api, self


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_spend_is_attributable_per_call():
    check_symptom_spend_is_attributable_per_call()
def test_symptom_endpoints_can_be_compared():
    check_symptom_endpoints_can_be_compared()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartllmcost — do these symptoms match yours?")
    print("=" * 72)
    cost = check_symptom_spend_is_attributable_per_call()
    print("\n[1] 'A surprise bill I cannot attribute.'")
    print(f"    token_cost(gpt-4o, 100k in / 20k out) -> ${cost}  -> priced per call, before the invoice")
    api, self = check_symptom_endpoints_can_be_compared()
    print("\n[2] 'No way to compare endpoints.'")
    print(f"    same load: hosted API ${api}  vs  self-hosted ${self}  -> the decision is now visible")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
