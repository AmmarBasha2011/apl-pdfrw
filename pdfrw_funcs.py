"""مولّد تلقائياً — مكتبة pdfrw لـ APL.

معالجة PDF.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdfrw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDFRW_FUNCS = {
    "بي_دي_إف_آر_دبليو_باجيميرج_باج_ميرج": "pdfrw.pagemerge.PageMerge",
    "بي_دي_إف_آر_دبليو_باجيميرج_باج_ميرج_أضف": "pdfrw.pagemerge.PageMerge.add",
    "بي_دي_إف_آر_دبليو_باجيميرج_باج_ميرج_ريندير": "pdfrw.pagemerge.PageMerge.render",
    "بي_دي_إف_آر_دبليو_باجيميرج_باج_ميرج_سيتباج": "pdfrw.pagemerge.PageMerge.setpage",
    "بي_دي_إف_آر_دبليو_باجيميرج_ريكت_X_وبج": "pdfrw.pagemerge.RectXObj",
    "بي_دي_إف_آر_دبليو_باجيميرج_ريكت_X_وبج_سكال": "pdfrw.pagemerge.RectXObj.scale",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير": "pdfrw.pdfreader.PdfReader",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_اقرأ_كل": "pdfrw.pdfreader.PdfReader.read_all",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_بادتوكين": "pdfrw.pdfreader.PdfReader.badtoken",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_بارس_كسريف_تابل": "pdfrw.pdfreader.PdfReader.parse_xref_table",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_بارس_كسريف_تدفق": "pdfrw.pdfreader.PdfReader.parse_xref_stream",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_بارسيكسريف": "pdfrw.pdfreader.PdfReader.parsexref",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_جلب_باج": "pdfrw.pdfreader.PdfReader.getPage",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_حمّل_تدفق_وبجيكتس": "pdfrw.pdfreader.PdfReader.load_stream_objects",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ديكريبت_كل": "pdfrw.pdfreader.PdfReader.decrypt_all",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ريداري": "pdfrw.pdfreader.PdfReader.readarray",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ريدباجيس": "pdfrw.pdfreader.PdfReader.readpages",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ريدستريم": "pdfrw.pdfreader.PdfReader.readstream",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ريديكت": "pdfrw.pdfreader.PdfReader.readdict",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_فيندستريم": "pdfrw.pdfreader.PdfReader.findstream",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_فيندكسريف": "pdfrw.pdfreader.PdfReader.findxref",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_فيندينديريكت": "pdfrw.pdfreader.PdfReader.findindirect",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_لودينديريكت": "pdfrw.pdfreader.PdfReader.loadindirect",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_ونكومبريس": "pdfrw.pdfreader.PdfReader.uncompress",
    "بي_دي_إف_آر_دبليو_بدفريدير_بدف_ريدير_يمبتي_وبج": "pdfrw.pdfreader.PdfReader.empty_obj",
    "بي_دي_إف_آر_دبليو_بدفوريتير_بدف_وريتير": "pdfrw.pdfwriter.PdfWriter",
    "بي_دي_إف_آر_دبليو_بدفوريتير_بدف_وريتير_أضف_باج": "pdfrw.pdfwriter.PdfWriter.addPage",
    "بي_دي_إف_آر_دبليو_بدفوريتير_بدف_وريتير_ادباجيس": "pdfrw.pdfwriter.PdfWriter.addpages",
    "بي_دي_إف_آر_دبليو_بدفوريتير_بدف_وريتير_اكتب": "pdfrw.pdfwriter.PdfWriter.write",
    "بي_دي_إف_آر_دبليو_بدفوريتير_بدف_وريتير_ماك_كانونيكال": "pdfrw.pdfwriter.PdfWriter.make_canonical",
    "بي_دي_إف_آر_دبليو_بدفوريتير_فورمات_وبجيكتس": "pdfrw.pdfwriter.FormatObjects",
    "بي_دي_إف_آر_دبليو_بدفوريتير_وسير_فمت": "pdfrw.pdfwriter.user_fmt",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_باجيكسوبج": "pdfrw.buildxobj.pagexobj",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_جلب_روتاتيون": "pdfrw.buildxobj.get_rotation",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_جيتريكتس": "pdfrw.buildxobj.getrects",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_دوكسوبج": "pdfrw.buildxobj.docxobj",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_دوّر_بوينت": "pdfrw.buildxobj.rotate_point",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_دوّر_ريكت": "pdfrw.buildxobj.rotate_rect",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_ذاكرة_مؤقتة_X_وبج": "pdfrw.buildxobj.CacheXObj",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_ذاكرة_مؤقتة_X_وبج_حمّل": "pdfrw.buildxobj.CacheXObj.load",
    "بي_دي_إف_آر_دبليو_بويلدكسوبج_عرض_معلومات": "pdfrw.buildxobj.ViewInfo",
    "بي_دي_إف_آر_دبليو_بي_23_ديفس_فروم_اري": "pdfrw.py23_diffs.from_array",
    "بي_دي_إف_آر_دبليو_بي_23_ديفس_كونفيرت_حمّل": "pdfrw.py23_diffs.convert_load",
    "بي_دي_إف_آر_دبليو_بي_23_ديفس_كونفيرت_ستور": "pdfrw.py23_diffs.convert_store",
    "بي_دي_إف_آر_دبليو_توريبورتلاب_ماكيرل": "pdfrw.toreportlab.makerl",
    "بي_دي_إف_آر_دبليو_توريبورتلاب_ماكيرل_ريكورس": "pdfrw.toreportlab.makerl_recurse",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس": "pdfrw.tokens.PdfTokens",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_استثناء": "pdfrw.tokens.PdfTokens.exception",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_التالي_افتراضي": "pdfrw.tokens.PdfTokens.next_default",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_خطأ": "pdfrw.tokens.PdfTokens.error",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_سيتستارت": "pdfrw.tokens.PdfTokens.setstart",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_فيندبارين": "pdfrw.tokens.PdfTokens.findparen",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_فيندتوك": "pdfrw.tokens.PdfTokens.findtok",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_مسج": "pdfrw.tokens.PdfTokens.msg",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_مولتيبل": "pdfrw.tokens.PdfTokens.multiple",
    "بي_دي_إف_آر_دبليو_توكينس_بدف_توكينس_وارنينج": "pdfrw.tokens.PdfTokens.warning",
    "بي_دي_إف_آر_دبليو_توكينس_لينيبوس": "pdfrw.tokens.linepos",
    "بي_دي_إف_آر_دبليو_فيندوبجس_باج_بير_كسوبج": "pdfrw.findobjs.page_per_xobj",
    "بي_دي_إف_آر_دبليو_فيندوبجس_تريفيال_كسوبجس": "pdfrw.findobjs.trivial_xobjs",
    "بي_دي_إف_آر_دبليو_فيندوبجس_جد_وبجيكتس": "pdfrw.findobjs.find_objects",
    "بي_دي_إف_آر_دبليو_فيندوبجس_وراب_وبجيكت": "pdfrw.findobjs.wrap_object",
    "بي_دي_إف_آر_دبليو_كريبت_AES_كريبت_صفّي": "pdfrw.crypt.AESCryptFilter",
    "بي_دي_إف_آر_دبليو_كريبت_AES_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.AESCryptFilter.decrypt_data",
    "بي_دي_إف_آر_دبليو_كريبت_RC_4_كريبت_صفّي": "pdfrw.crypt.RC4CryptFilter",
    "بي_دي_إف_آر_دبليو_كريبت_RC_4_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.RC4CryptFilter.decrypt_data",
    "بي_دي_إف_آر_دبليو_كريبت_إنشاء_مفتاح": "pdfrw.crypt.create_key",
    "بي_دي_إف_آر_دبليو_كريبت_إنشاء_وسير_هاش": "pdfrw.crypt.create_user_hash",
    "بي_دي_إف_آر_دبليو_كريبت_تشيك_وسير_باسورد": "pdfrw.crypt.check_user_password",
    "بي_دي_إف_آر_دبليو_كريبت_ديكريبت_وبجيكتس": "pdfrw.crypt.decrypt_objects",
    "بي_دي_إف_آر_دبليو_كريبت_ستريموبجيكتس": "pdfrw.crypt.streamobjects",
    "بي_دي_إف_آر_دبليو_كريبت_يدينتيتي_كريبت_صفّي": "pdfrw.crypt.IdentityCryptFilter",
    "بي_دي_إف_آر_دبليو_كريبت_يدينتيتي_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.IdentityCryptFilter.decrypt_data",
    "بي_دي_إف_آر_دبليو_كومبريس_كومبريس": "pdfrw.compress.compress",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري": "pdfrw.objects.pdfarray.PdfArray",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري_احذف": "pdfrw.objects.pdfarray.PdfArray.remove",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري_اسحب": "pdfrw.objects.pdfarray.PdfArray.pop",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري_رتّب": "pdfrw.objects.pdfarray.PdfArray.sort",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري_عدد": "pdfrw.objects.pdfarray.PdfArray.count",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفاري_بدف_اري_فهرس": "pdfrw.objects.pdfarray.PdfArray.index",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس": "pdfrw.objects.pdfdict.PdfDict",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_اسحب": "pdfrw.objects.pdfdict.PdfDict.pop",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_اسحب_عنصراً": "pdfrw.objects.pdfdict.PdfDict.popitem",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_انسخ": "pdfrw.objects.pdfdict.PdfDict.copy",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_جلب": "pdfrw.objects.pdfdict.PdfDict.get",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_عناصر": "pdfrw.objects.pdfdict.PdfDict.items",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_قيم": "pdfrw.objects.pdfdict.PdfDict.values",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_مفاتيح": "pdfrw.objects.pdfdict.PdfDict.keys",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_يتيرفالويس": "pdfrw.objects.pdfdict.PdfDict.itervalues",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_يتيركيس": "pdfrw.objects.pdfdict.PdfDict.iterkeys",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_بدف_قاموس_يتيريتيمس": "pdfrw.objects.pdfdict.PdfDict.iteritems",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفديكت_ينديريكت_بدف_قاموس": "pdfrw.objects.pdfdict.IndirectPdfDict",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص": "pdfrw.objects.pdfstring.PdfString",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_إلى_بايتات": "pdfrw.objects.pdfstring.PdfString.to_bytes",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ديكود": "pdfrw.objects.pdfstring.PdfString.decode",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ديكود_ليتيرال": "pdfrw.objects.pdfstring.PdfString.decode_literal",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ديكود_هيكس": "pdfrw.objects.pdfstring.PdfString.decode_hex",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_فروم_بايتات": "pdfrw.objects.pdfstring.PdfString.from_bytes",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_فروم_ونيكود": "pdfrw.objects.pdfstring.PdfString.from_unicode",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ينكود": "pdfrw.objects.pdfstring.PdfString.encode",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ينيت_ونيسكابيس": "pdfrw.objects.pdfstring.PdfString.init_unescapes",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_بدف_نص_ينيت_يسكابيس": "pdfrw.objects.pdfstring.PdfString.init_escapes",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفسترينج_جد_بدفدوسينكودينج": "pdfrw.objects.pdfstring.find_pdfdocencoding",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفنام_أساس_بدف_اسم": "pdfrw.objects.pdfname.BasePdfName",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفنام_أساس_بدف_اسم_قسّم_إلى_ديكود": "pdfrw.objects.pdfname.BasePdfName.split_to_decode",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفنام_أساس_بدف_اسم_قسّم_إلى_ينكود": "pdfrw.objects.pdfname.BasePdfName.split_to_encode",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفوبجيكت_بدف_وبجيكت": "pdfrw.objects.pdfobject.PdfObject",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفينديريكت_بدف_ينديريكت": "pdfrw.objects.pdfindirect.PdfIndirect",
    "بي_دي_إف_آر_دبليو_وبجيكتس_بدفينديريكت_بدف_ينديريكت_ريل_قيمة": "pdfrw.objects.pdfindirect.PdfIndirect.real_value",
    "بي_دي_إف_آر_دبليو_ونكومبريس_ستريموبجيكتس": "pdfrw.uncompress.streamobjects",
    "بي_دي_إف_آر_دبليو_ونكومبريس_فلات_بنج": "pdfrw.uncompress.flate_png",
    "بي_دي_إف_آر_دبليو_ونكومبريس_ونكومبريس": "pdfrw.uncompress.uncompress",
    "بي_دي_إف_آر_دبليو_يرورس_بدف_اوتبوت_خطأ": "pdfrw.errors.PdfOutputError",
    "بي_دي_إف_آر_دبليو_يرورس_بدف_بارس_خطأ": "pdfrw.errors.PdfParseError",
    "بي_دي_إف_آر_دبليو_يرورس_بدف_خطأ": "pdfrw.errors.PdfError",
    "بي_دي_إف_آر_دبليو_يرورس_بدف_نوت_يمبليمينتيد_خطأ": "pdfrw.errors.PdfNotImplementedError",
}

PDFRW_CONSTS = {
    "بي_دي_إف_آر_دبليو_كريبت_HAS_كريبتو": "pdfrw.crypt.HAS_CRYPTO",
}

IMPORT_MODULES = ['pdfrw', 'pdfrw.buildxobj', 'pdfrw.compress', 'pdfrw.crypt', 'pdfrw.errors', 'pdfrw.findobjs', 'pdfrw.objects.pdfarray', 'pdfrw.objects.pdfdict', 'pdfrw.objects.pdfindirect', 'pdfrw.objects.pdfname', 'pdfrw.objects.pdfobject', 'pdfrw.objects.pdfstring', 'pdfrw.pagemerge', 'pdfrw.pdfreader', 'pdfrw.pdfwriter', 'pdfrw.py23_diffs', 'pdfrw.tokens', 'pdfrw.toreportlab', 'pdfrw.uncompress']
IMPORT_CHECK = r"(?<![\w.])(?:pdfrw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDFRW_HELP = [
    "# pdfrw - معالجة PDF",
]

_PDFRW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdfrw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDFRW_CONSTS:
        return PDFRW_CONSTS[word]
    if word in PDFRW_FUNCS:
        return PDFRW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDFRW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDFRW_TOKEN.sub(_pdfrw_replace, text)
