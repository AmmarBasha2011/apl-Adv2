"""مولّد تلقائياً — مكتبة Adv2 لـ APL.

مكتبة Adv2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Adv2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADV2_FUNCS = {
    "ادف_2_ادف_2_ملف_ادف_2_ريدير": "Adv2.Adv2File.Adv2reader",
    "ادف_2_ادف_2_ملف_ادف_2_ريدير_أغلق_ملف": "Adv2.Adv2File.Adv2reader.closeFile",
    "ادف_2_ادف_2_ملف_ادف_2_ريدير_جلب_ادف_ملف_ميتا_بيانات": "Adv2.Adv2File.Adv2reader.getAdvFileMetaData",
    "ادف_2_ادف_2_ملف_ادف_2_ريدير_جلب_فهرس_ينتريس": "Adv2.Adv2File.Adv2reader.getIndexEntries",
    "ادف_2_ادف_2_ملف_ادف_2_ريدير_جلب_كاليب_يماج_اند_ستاتوس_بيانات": "Adv2.Adv2File.Adv2reader.getCalibImageAndStatusData",
    "ادف_2_ادف_2_ملف_ادف_2_ريدير_جلب_مين_يماج_اند_ستاتوس_بيانات": "Adv2.Adv2File.Adv2reader.getMainImageAndStatusData",
    "ادف_2_ادف_2_ملف_يكسيرسيسير": "Adv2.Adv2File.exerciser",
    "ادف_2_ادف_ادف_2_تاج_نوع": "Adv2.Adv.Adv2TagType",
    "ادف_2_ادف_ادف_فرام_معلومات": "Adv2.Adv.AdvFrameInfo",
    "ادف_2_ادف_ادف_فهرس_ينتري": "Adv2.Adv.AdvIndexEntry",
    "ادف_2_ادف_ادف_ملف_معلومات": "Adv2.Adv.AdvFileInfo",
    "ادف_2_ادف_ادف_يماج_لياوت_معلومات": "Adv2.Adv.AdvImageLayoutInfo",
    "ادف_2_ادف_تاج_زوج_نوع": "Adv2.Adv.TagPairType",
    "ادف_2_ادف_تدفق_يد": "Adv2.Adv.StreamId",
    "ادف_2_ادف_خطأ_ادف_ليب_استثناء": "Adv2.AdvError.AdvLibException",
    "ادف_2_ادف_خطأ_ريسولف_خطأ_ميساج": "Adv2.AdvError.ResolveErrorMessage",
    "ادف_2_ادف_ليب_ادف_أغلق_ملف": "Adv2.AdvLib.AdvCloseFile",
    "ادف_2_ادف_ليب_ادف_افتح_ملف": "Adv2.AdvLib.AdvOpenFile",
    "ادف_2_ادف_ليب_ادف_جلب_ملف_فيرسيون": "Adv2.AdvLib.AdvGetFileVersion",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_تاج_زوج_قيم": "Adv2.AdvLib.AdvVer2_GetTagPairValues",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_UTF_8_نص": "Adv2.AdvLib.AdvVer2_GetStatusTagUTF8String",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_U_صحيح_8": "Adv2.AdvLib.AdvVer2_GetStatusTagUInt8",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_ريل": "Adv2.AdvLib.AdvVer2_GetStatusTagReal",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_صحيح_16": "Adv2.AdvLib.AdvVer2_GetStatusTagInt16",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_صحيح_32": "Adv2.AdvLib.AdvVer2_GetStatusTagInt32",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_صحيح_64": "Adv2.AdvLib.AdvVer2_GetStatusTagInt64",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_ستاتوس_تاج_معلومات": "Adv2.AdvLib.AdvVer2_GetStatusTagInfo",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_فرام_بيكسيلس": "Adv2.AdvLib.AdvVer2_GetFramePixels",
    "ادف_2_ادف_ليب_ادف_فير_2_جلب_فهرس_ينتريس": "Adv2.AdvLib.AdvVer2_GetIndexEntries",
    "ادف_2_ادف_ليب_جلب_ليبراري_بلاتفورم_يد": "Adv2.AdvLib.GetLibraryPlatformId",
    "ادف_2_ادف_ليب_جلب_ليبراري_بيتنيس": "Adv2.AdvLib.GetLibraryBitness",
    "ادف_2_ادف_ليب_جلب_ليبراري_فيرسيون": "Adv2.AdvLib.GetLibraryVersion",
    "ادف_2_فيرسيون_فيرسيون": "Adv2.Version.version",
}

ADV2_CONSTS = {
    "ادف_2_ادف_2_ملف_S_OK": "Adv2.Adv2File.S_OK",
    "ادف_2_ادف_خطأ_S_OK": "Adv2.AdvError.S_OK",
    "ادف_2_ادف_ليب_RET_VAL_MASK": "Adv2.AdvLib.RET_VAL_MASK",
    "ادف_2_ادف_ليب_S_OK": "Adv2.AdvLib.S_OK",
}

IMPORT_MODULES = ['Adv2', 'Adv2.Adv', 'Adv2.Adv2File', 'Adv2.AdvError', 'Adv2.AdvLib', 'Adv2.Version']
IMPORT_CHECK = r"(?<![\w.])(?:Adv2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADV2_HELP = [
    "# Adv2 - مكتبة Adv2 للغة APL",
]

_ADV2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _Adv2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADV2_CONSTS:
        return ADV2_CONSTS[word]
    if word in ADV2_FUNCS:
        return ADV2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADV2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADV2_TOKEN.sub(_Adv2_replace, text)
