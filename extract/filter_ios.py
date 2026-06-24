"""iOS 岗位识别兼容层。"""
from extract.filter_jobs import in_beijing, match_direction


def match_ios(title="", jd_text=""):
    return match_direction("ios", title, jd_text)
