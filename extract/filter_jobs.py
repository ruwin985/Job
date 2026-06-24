"""岗位方向识别与字段归一化。"""
import re

import config

_REGION = [k.lower() for k in config.REGION_KEYWORDS]
_LATIN_WORDS = {
    "ios", "objective-c", "objective c", "swift", "swiftui", "app",
    "android", "kotlin", "java", "jetpack", "compose",
}


def _compile_patterns(keywords):
    latin = []
    cjk = []
    for keyword in keywords:
        norm = (keyword or "").strip().lower()
        if not norm:
            continue
        if norm in _LATIN_WORDS:
            latin.append((norm, re.compile(r"(?<![a-z])" + re.escape(norm) + r"(?![a-z])")))
        else:
            cjk.append(norm)
    return latin, cjk


_DIRECTION_CACHE = {}


def _direction_spec(direction):
    key = (direction or "").strip().lower()
    spec = config.JOB_DIRECTIONS.get(key)
    if not spec:
        for canonical, candidate in config.JOB_DIRECTIONS.items():
            aliases = [a.lower() for a in candidate.get("aliases", [])]
            if key == candidate.get("label", "").lower() or key in aliases:
                key = canonical
                spec = candidate
                break
    if not spec:
        raise ValueError(f"不支持的方向: {direction}")
    if key not in _DIRECTION_CACHE:
        latin, cjk = _compile_patterns(spec["keywords"])
        _DIRECTION_CACHE[key] = {
            "label": spec["label"],
            "negative": [k.lower() for k in spec.get("negative", [])],
            "latin": latin,
            "cjk": cjk,
        }
    return _DIRECTION_CACHE[key]


def supported_directions():
    return list(config.JOB_DIRECTIONS.keys())


def normalize_direction(direction):
    key = (direction or "").strip().lower()
    if key in config.JOB_DIRECTIONS:
        return key
    for canonical, candidate in config.JOB_DIRECTIONS.items():
        aliases = [a.lower() for a in candidate.get("aliases", [])]
        if key == candidate.get("label", "").lower() or key in aliases:
            return canonical
    raise ValueError(f"不支持的方向: {direction}")


def _hits(text, spec):
    out = []
    for keyword, rx in spec["latin"]:
        if rx.search(text):
            out.append(keyword)
    out += [keyword for keyword in spec["cjk"] if keyword in text]
    return out


def match_direction(direction, title="", jd_text=""):
    """返回 (is_match, match_reason)。标题命中权重高于 JD。"""
    spec = _direction_spec(direction)
    title_l = (title or "").lower()
    jd_l = (jd_text or "").lower()
    blob = title_l + " " + jd_l

    if any(neg in blob for neg in spec["negative"]):
        return False, None

    hits = _hits(title_l, spec)
    where = "标题"
    if not hits:
        hits = _hits(jd_l, spec)
        where = "JD"
    if not hits:
        return False, None
    return True, f"{where}命中: {', '.join(hits)}"


def in_beijing(location="", jd_text=""):
    """工作地点是否北京（用于过滤；地点缺失时返回 None 表示未知）。"""
    blob = (location or "").lower() + " " + (jd_text or "").lower()
    if not blob.strip():
        return None
    return any(region in blob for region in _REGION)
