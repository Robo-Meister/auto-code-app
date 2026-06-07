def build_repo_index(repo_url: str, path_scope: str=None, index_backend: str='faiss'):
    # TODO: clone repo, chunk files, embed via InternalAI, upsert to FAISS/Qdrant
    return {'index_ref': f'{index_backend}://index/placeholder'}
