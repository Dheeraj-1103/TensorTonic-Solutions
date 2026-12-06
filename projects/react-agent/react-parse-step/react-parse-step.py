def parse_react_step(text: str) -> dict:
    result = {
        "thought": None,
        "action": None,
        "action_input": None,
        "final_answer": None
    }
    labels = {
        "Thought:": "thought",
        "Action:": "action",
        "Action Input:": "action_input",
        "Final Answer:": "final_answer"
    }
    for line in text.splitlines():
        line = line.strip()
        label,sep,value= line.partition(":")
        key= labels.get(label+":")
        if key is not None and result[key] is None:
            result[key]=value.strip()
    return result