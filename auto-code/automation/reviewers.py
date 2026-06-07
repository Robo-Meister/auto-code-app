def static_scan(policy: dict):
    # TODO: implement AST/regex checks against policy
    return {'findings': []}

def decide_next(stop_on_green: bool, remaining_rounds: int):
    # TODO: read CI status; if green and stop_on_green -> halt
    return {'continue': remaining_rounds > 0}
