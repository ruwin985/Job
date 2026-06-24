"""全局配置：关键词、地区、ATS 域名表、限速等。"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "jobs.db"
COMPANIES_JSON = DATA_DIR / "companies.json"
EXPORT_XLSX = DATA_DIR / "jobs.xlsx"
RECENT_MONTHS = 6  # 仅导出近 N 个月内发布的岗位
CACHE_DIR = DATA_DIR / "cache"
CACHE_DIR.mkdir(exist_ok=True)

# 抓取限速与请求
REQUEST_TIMEOUT = 20
RATE_LIMIT_SECONDS = 1.0  # 每请求最小间隔
MAX_RETRIES = 3
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)

JOB_DIRECTIONS = {
    "ios": {
        "label": "iOS",
        "aliases": ["iphone", "apple"],
        "keywords": [
            "ios", "objective-c", "objective c", "swift", "swiftui",
            "移动端开发", "客户端开发", "移动开发", "app开发", "苹果开发", "客户端"
        ],
        "negative": ["仅android", "android only"],
        "export_path": DATA_DIR / "ios_jobs_近半年.xlsx",
        "sheet_name": "iOS岗位_近半年",
    },
    "android": {
        "label": "Android",
        "aliases": ["安卓"],
        "keywords": [
            "android", "安卓", "kotlin", "java", "jetpack", "compose",
            "移动端开发", "客户端开发", "移动开发", "app开发", "客户端"
        ],
        "negative": ["仅ios", "ios only"],
        "export_path": DATA_DIR / "android_jobs_近半年.xlsx",
        "sheet_name": "Android岗位_近半年",
    },
    "frontend": {
        "label": "前端",
        "aliases": ["fe", "web前端", "前端开发"],
        "keywords": [
            "frontend", "front-end", "javascript", "typescript", "react",
            "vue", "web前端", "前端", "小程序"
        ],
        "negative": [],
        "export_path": DATA_DIR / "frontend_jobs_近半年.xlsx",
        "sheet_name": "前端岗位_近半年",
    },
    "backend": {
        "label": "后端",
        "aliases": ["be", "server", "服务端", "后端开发"],
        "keywords": [
            "backend", "back-end", "golang", "java", "python", "服务端", "后端"
        ],
        "negative": [],
        "export_path": DATA_DIR / "backend_jobs_近半年.xlsx",
        "sheet_name": "后端岗位_近半年",
    },
    "qa": {
        "label": "测试",
        "aliases": ["test", "testing", "qa", "测试开发"],
        "keywords": [
            "qa", "test", "testing", "测试", "自动化测试", "测试开发", "质量保障"
        ],
        "negative": [],
        "export_path": DATA_DIR / "qa_jobs_近半年.xlsx",
        "sheet_name": "测试岗位_近半年",
    },
    "product": {
        "label": "产品",
        "aliases": ["pm", "product manager", "产品经理"],
        "keywords": [
            "product", "pm", "product manager", "产品", "产品经理", "产品策划"
        ],
        "negative": [],
        "export_path": DATA_DIR / "product_jobs_近半年.xlsx",
        "sheet_name": "产品岗位_近半年",
    },
    "data": {
        "label": "数据",
        "aliases": ["数据开发", "数据分析", "data analyst", "data engineer"],
        "keywords": [
            "data", "sql", "etl", "bi", "数据", "数据开发", "数据分析", "数据工程师"
        ],
        "negative": [],
        "export_path": DATA_DIR / "data_jobs_近半年.xlsx",
        "sheet_name": "数据岗位_近半年",
    },
    "algorithm": {
        "label": "算法",
        "aliases": ["algo", "ml", "ai", "算法工程师", "机器学习"],
        "keywords": [
            "algorithm", "algo", "machine learning", "ml", "ai", "算法", "机器学习", "深度学习"
        ],
        "negative": [],
        "export_path": DATA_DIR / "algorithm_jobs_近半年.xlsx",
        "sheet_name": "算法岗位_近半年",
    },
    "ops": {
        "label": "运维",
        "aliases": ["devops", "sre", "运维开发", "平台运维"],
        "keywords": [
            "ops", "devops", "sre", "运维", "运维开发", "平台运维", "系统运维"
        ],
        "negative": [],
        "export_path": DATA_DIR / "ops_jobs_近半年.xlsx",
        "sheet_name": "运维岗位_近半年",
    },
    "design": {
        "label": "设计",
        "aliases": ["ui", "ux", "交互", "视觉设计"],
        "keywords": [
            "design", "ui", "ux", "designer", "设计", "交互", "视觉设计", "用户体验"
        ],
        "negative": [],
        "export_path": DATA_DIR / "design_jobs_近半年.xlsx",
        "sheet_name": "设计岗位_近半年",
    },
}

# 目标地区关键词（工作地点过滤）
REGION_KEYWORDS = ["北京", "beijing"]

# ATS 平台域名特征 → 平台类型
ATS_DOMAINS = {
    "beisen": ["zhiye.com", "nbosshr.com", "italent.cn", "beisen.com"],
    "wecruit": ["hotjob.cn"],  # 北森 Wecruit（明文 form 接口）
    "dayee": ["dayee.com", "dayeasy.com.cn"],
    "moka": ["mokahr.com"],
    "zhilian": ["zhaopin.com", "highpin.cn"],
}

# 招聘页常见路径（官网探测用）
CAREER_PATHS = [
    "/careers", "/career", "/zhaopin", "/join", "/jobs",
    "/recruit", "/recruitment", "/hr", "/rczp", "/zp",
]
