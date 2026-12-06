def advance_agent_state(state: dict, step: dict, observation) -> dict:
    new_state = state.copy()

    scratchpad = state.get("scratchpad", "")
    trajectory = list(state.get("trajectory", []))
    status = state.get("status", "running")
    final_answer = state.get("final_answer", None)

    thought = step.get("thought") or ""
    step_final_answer = step.get("final_answer")

    if step_final_answer is not None:
        status = "completed"
        final_answer = step_final_answer
        scratchpad += f"Thought: {thought}\nFinal Answer: {step_final_answer}"
    else:
        action = step.get("action")
        action_input = step.get("action_input")

        trajectory.append({
            "action": action,
            "action_input": action_input,
            "observation": observation,
        })

        scratchpad += (
            f"Thought: {thought}\n"
            f"Action: {action}\n"
            f"Action Input: {action_input}\n"
            f"Observation: {observation}\n"
        )

    new_state["scratchpad"] = scratchpad
    new_state["trajectory"] = trajectory
    new_state["status"] = status
    new_state["final_answer"] = final_answer

    return new_state