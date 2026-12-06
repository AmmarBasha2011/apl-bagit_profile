"""مولّد تلقائياً — مكتبة bagit_profile لـ APL.

مكتبة bagit_profile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bagit_profile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAGIT_PROFILE_FUNCS = {
    "باجيت_بروفيل_بروفيل": "bagit_profile.Profile",
    "باجيت_بروفيل_بروفيل_جلب_بروفيل": "bagit_profile.Profile.get_profile",
    "باجيت_بروفيل_بروفيل_فاليدات": "bagit_profile.Profile.validate",
    "باجيت_بروفيل_بروفيل_فاليدات_اكسيبت_باجيت_فيرسيون": "bagit_profile.Profile.validate_accept_bagit_version",
    "باجيت_بروفيل_بروفيل_فاليدات_الو_فيتش": "bagit_profile.Profile.validate_allow_fetch",
    "باجيت_بروفيل_بروفيل_فاليدات_باج_معلومات": "bagit_profile.Profile.validate_bag_info",
    "باجيت_بروفيل_بروفيل_فاليدات_باجيت_بروفيل": "bagit_profile.Profile.validate_bagit_profile",
    "باجيت_بروفيل_بروفيل_فاليدات_باجيت_بروفيل_اكسيبت_باجيت_فيرسيونس": "bagit_profile.Profile.validate_bagit_profile_accept_bagit_versions",
    "باجيت_بروفيل_بروفيل_فاليدات_باجيت_بروفيل_باج_معلومات": "bagit_profile.Profile.validate_bagit_profile_bag_info",
    "باجيت_بروفيل_بروفيل_فاليدات_باجيت_بروفيل_معلومات": "bagit_profile.Profile.validate_bagit_profile_info",
    "باجيت_بروفيل_بروفيل_فاليدات_بيلود_مانيفيستس_الويد": "bagit_profile.Profile.validate_payload_manifests_allowed",
    "باجيت_بروفيل_بروفيل_فاليدات_تاج_فيليس_الويد": "bagit_profile.Profile.validate_tag_files_allowed",
    "باجيت_بروفيل_بروفيل_فاليدات_تاج_فيليس_ريكويريد": "bagit_profile.Profile.validate_tag_files_required",
    "باجيت_بروفيل_بروفيل_فاليدات_تاج_مانيفيستس_الويد": "bagit_profile.Profile.validate_tag_manifests_allowed",
    "باجيت_بروفيل_بروفيل_فاليدات_تاج_مانيفيستس_ريكويريد": "bagit_profile.Profile.validate_tag_manifests_required",
    "باجيت_بروفيل_بروفيل_فاليدات_سيرياليزاتيون": "bagit_profile.Profile.validate_serialization",
    "باجيت_بروفيل_بروفيل_فاليدات_مانيفيستس_ريكويريد": "bagit_profile.Profile.validate_manifests_required",
    "باجيت_بروفيل_بروفيل_فاليداتيون_خطأ": "bagit_profile.ProfileValidationError",
    "باجيت_بروفيل_بروفيل_فاليداتيون_ريبورت": "bagit_profile.ProfileValidationReport",
    "باجيت_بروفيل_بروفيل_مانيفيست_الجوريثمس": "bagit_profile.Profile.manifest_algorithms",
    "باجيت_بروفيل_بروفيل_نورماليز_تاج": "bagit_profile.Profile.normalize_tag",
    "باجيت_بروفيل_جد_تاج_فيليس": "bagit_profile.find_tag_files",
    "باجيت_بروفيل_فنماتش_أي": "bagit_profile.fnmatch_any",
}

BAGIT_PROFILE_CONSTS = {
}

IMPORT_MODULES = ['bagit_profile']
IMPORT_CHECK = r"(?<![\w.])(?:bagit_profile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAGIT_PROFILE_HELP = [
    "# bagit_profile - مكتبة bagit_profile للغة APL",
]

_BAGIT_PROFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bagit_profile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAGIT_PROFILE_CONSTS:
        return BAGIT_PROFILE_CONSTS[word]
    if word in BAGIT_PROFILE_FUNCS:
        return BAGIT_PROFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAGIT_PROFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAGIT_PROFILE_TOKEN.sub(_bagit_profile_replace, text)
