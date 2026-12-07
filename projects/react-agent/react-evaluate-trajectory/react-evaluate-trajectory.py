def evaluate_agent_trajectory(
    actual_calls: list, expected_calls: list, mode: str, max_steps: int
) -> dict:
    """
    Returns a dictionary with boolean pass/budget flags and integer step counts.
    """
    def calls_match(actual: dict, expected: dict) -> bool:
        return (
            actual["action"] == expected["action"]
            and actual["action_input"] == expected["action_input"]
        )

    required_steps = len(expected_calls)
    extra_steps = max(0, len(actual_calls) - required_steps)
    within_budget = len(actual_calls) <= max_steps

    if mode == "strict":
        matched_steps = sum(
            1 for actual, expected in zip(actual_calls, expected_calls)
            if calls_match(actual, expected)
        )
        sequence_passed = (
            len(actual_calls) == required_steps and matched_steps == required_steps
        )
    else:  # ordered_subset
        matched_steps = 0
        for actual in actual_calls:
            if matched_steps < required_steps and calls_match(
                actual, expected_calls[matched_steps]
            ):
                matched_steps += 1
        sequence_passed = matched_steps == required_steps

    return {
        "passed": sequence_passed and within_budget,
        "matched_steps": matched_steps,
        "required_steps": required_steps,
        "extra_steps": extra_steps,
        "within_budget": within_budget,
    }