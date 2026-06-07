def trigger(repo_url: str, branch: str):
    # TODO: call CI provider to run pipeline
    return {'status': 'queued'}

def trigger_for_pr(pr_number: int):
    # TODO: trigger CI for PR and wait/parse result
    return {'status': 'completed', 'conclusion': 'success'}
