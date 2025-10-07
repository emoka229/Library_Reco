from typing import Tuple
from .domain import Tag, Genre

def flatten_tags(tags: Tuple[Tag, ...], root_id: str) -> Tuple[Tag, ...]:
    id_map = {t.id: t for t in tags}
    children = {}
    for t in tags:
        children.setdefault(t.parent_id, []).append(t.id)
    result = []
    def _dfs(tid):
        if tid is None:
            return
        result.append(id_map[tid])
        for c in children.get(tid, []):
            _dfs(c)
    _dfs(root_id)
    return tuple(result)

def collect_subgenres(genres: Tuple[Genre, ...], root_id: str) -> Tuple[str, ...]:
    children = {}
    for g in genres:
        children.setdefault(g.parent_id, []).append(g.id)
    out = []
    def _recur(gid):
        out.append(gid)
        for c in children.get(gid, []):
            _recur(c)
    _recur(root_id)
    return tuple(out)
