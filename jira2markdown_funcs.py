"""مولّد تلقائياً — مكتبة jira2markdown لـ APL.

مكتبة jira2markdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jira2markdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JIRA2MARKDOWN_FUNCS = {
    "جيرا_2_ماركدون_بارسير_كونفيرت": "jira2markdown.parser.convert",
    "جيرا_2_ماركدون_كلي_مين": "jira2markdown.cli.main",
    "جيرا_2_ماركدون_ماركوب_أساس_مجرد_ماركوب": "jira2markdown.markup.base.AbstractMarkup",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_بانيل": "jira2markdown.markup.advanced.Panel",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_بانيل_اكتيون": "jira2markdown.markup.advanced.Panel.action",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_كود": "jira2markdown.markup.advanced.Code",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_كود_اكتيون": "jira2markdown.markup.advanced.Code.action",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_نوفورمات": "jira2markdown.markup.advanced.Noformat",
    "جيرا_2_ماركدون_ماركوب_ادفانسيد_نوفورمات_اكتيون": "jira2markdown.markup.advanced.Noformat.action",
    "جيرا_2_ماركدون_ماركوب_تابليس_تابل": "jira2markdown.markup.tables.Table",
    "جيرا_2_ماركدون_ماركوب_تابليس_تابل_اكتيون": "jira2markdown.markup.tables.Table.action",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة": "jira2markdown.markup.lists.List",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة_اكتيون": "jira2markdown.markup.lists.List.action",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت": "jira2markdown.markup.lists.ListIndent",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_بارس_يمبل": "jira2markdown.markup.lists.ListIndent.parseImpl",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_حالة": "jira2markdown.markup.lists.ListIndentState",
    "جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_حالة_ريسيت": "jira2markdown.markup.lists.ListIndentState.reset",
    "جيرا_2_ماركدون_ماركوب_ليستس_ورديريد_قائمة": "jira2markdown.markup.lists.OrderedList",
    "جيرا_2_ماركدون_ماركوب_ليستس_ونورديريد_قائمة": "jira2markdown.markup.lists.UnorderedList",
    "جيرا_2_ماركدون_ماركوب_ليستس_ونورديريد_قائمة_اكتيون": "jira2markdown.markup.lists.UnorderedList.action",
    "جيرا_2_ماركدون_ماركوب_لينكس_اتاتشمينت": "jira2markdown.markup.links.Attachment",
    "جيرا_2_ماركدون_ماركوب_لينكس_اتاتشمينت_اكتيون": "jira2markdown.markup.links.Attachment.action",
    "جيرا_2_ماركدون_ماركوب_لينكس_لينك": "jira2markdown.markup.links.Link",
    "جيرا_2_ماركدون_ماركوب_لينكس_لينك_اكتيون": "jira2markdown.markup.links.Link.action",
    "جيرا_2_ماركدون_ماركوب_لينكس_ميل_إلى": "jira2markdown.markup.links.MailTo",
    "جيرا_2_ماركدون_ماركوب_لينكس_ميل_إلى_اكتيون": "jira2markdown.markup.links.MailTo.action",
    "جيرا_2_ماركدون_ماركوب_لينكس_مينتيون": "jira2markdown.markup.links.Mention",
    "جيرا_2_ماركدون_ماركوب_لينكس_مينتيون_اكتيون": "jira2markdown.markup.links.Mention.action",
    "جيرا_2_ماركدون_ماركوب_لينكس_ورل": "jira2markdown.markup.links.Url",
    "جيرا_2_ماركدون_ماركوب_نص_بريكس_رولير": "jira2markdown.markup.text_breaks.Ruler",
    "جيرا_2_ماركدون_ماركوب_نص_بريكس_سطر_بريك": "jira2markdown.markup.text_breaks.LineBreak",
    "جيرا_2_ماركدون_ماركوب_نص_بريكس_مداش": "jira2markdown.markup.text_breaks.Mdash",
    "جيرا_2_ماركدون_ماركوب_نص_بريكس_نداش": "jira2markdown.markup.text_breaks.Ndash",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بلوك_كوت": "jira2markdown.markup.text_effects.BlockQuote",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بلوك_كوت_اكتيون": "jira2markdown.markup.text_effects.BlockQuote.action",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد": "jira2markdown.markup.text_effects.Bold",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ": "jira2markdown.markup.text_effects.Strikethrough",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_جلب_يجنور_يكسبر": "jira2markdown.markup.text_effects.Strikethrough.get_ignore_expr",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت": "jira2markdown.markup.text_effects.Subscript",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_جلب_يجنور_يكسبر": "jira2markdown.markup.text_effects.Subscript.get_ignore_expr",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت": "jira2markdown.markup.text_effects.Superscript",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_جلب_يجنور_يكسبر": "jira2markdown.markup.text_effects.Superscript.get_ignore_expr",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوت": "jira2markdown.markup.text_effects.Quote",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوت_اكتيون": "jira2markdown.markup.text_effects.Quote.action",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت": "jira2markdown.markup.text_effects.QuotedElement",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_اكتيون": "jira2markdown.markup.text_effects.QuotedElement.action",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_جلب_يجنور_يكسبر": "jira2markdown.markup.text_effects.QuotedElement.get_ignore_expr",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كولور": "jira2markdown.markup.text_effects.Color",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كولور_اكتيون": "jira2markdown.markup.text_effects.Color.action",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_مونوسباسيد": "jira2markdown.markup.text_effects.Monospaced",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_مونوسباسيد_اكتيون": "jira2markdown.markup.text_effects.Monospaced.action",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين": "jira2markdown.markup.text_effects.Underline",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يسك_سبيسيال_تشارس": "jira2markdown.markup.text_effects.EscSpecialChars",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس": "jira2markdown.markup.text_effects.Emphasis",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت": "jira2markdown.markup.text_effects.InlineQuote",
    "جيرا_2_ماركدون_ماركوب_هيدينجس_هيدينجس": "jira2markdown.markup.headings.Headings",
    "جيرا_2_ماركدون_ماركوب_هيدينجس_هيدينجس_اكتيون": "jira2markdown.markup.headings.Headings.action",
    "جيرا_2_ماركدون_ماركوب_يماجيس_يماج": "jira2markdown.markup.images.Image",
    "جيرا_2_ماركدون_ماركوب_يماجيس_يماج_اكتيون": "jira2markdown.markup.images.Image.action",
    "جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس": "jira2markdown.elements.MarkupElements",
    "جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_أدرج_بعد": "jira2markdown.elements.MarkupElements.insert_after",
    "جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_ريبلاك": "jira2markdown.elements.MarkupElements.replace",
    "جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_يكسبر": "jira2markdown.elements.MarkupElements.expr",
}

JIRA2MARKDOWN_CONSTS = {
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد_QUOTE_CHAR": "jira2markdown.markup.text_effects.Bold.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد_TOKEN": "jira2markdown.markup.text_effects.Bold.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_QUOTE_CHAR": "jira2markdown.markup.text_effects.Strikethrough.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_TOKEN": "jira2markdown.markup.text_effects.Strikethrough.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_END_QUOTE_CHAR": "jira2markdown.markup.text_effects.Subscript.END_QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_QUOTE_CHAR": "jira2markdown.markup.text_effects.Subscript.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_TOKEN": "jira2markdown.markup.text_effects.Subscript.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_END_QUOTE_CHAR": "jira2markdown.markup.text_effects.Superscript.END_QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_QUOTE_CHAR": "jira2markdown.markup.text_effects.Superscript.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_TOKEN": "jira2markdown.markup.text_effects.Superscript.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_END_QUOTE_CHAR": "jira2markdown.markup.text_effects.QuotedElement.END_QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_QUOTE_CHAR": "jira2markdown.markup.text_effects.QuotedElement.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_TOKEN": "jira2markdown.markup.text_effects.QuotedElement.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_END_QUOTE_CHAR": "jira2markdown.markup.text_effects.Underline.END_QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_QUOTE_CHAR": "jira2markdown.markup.text_effects.Underline.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_TOKEN": "jira2markdown.markup.text_effects.Underline.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس_QUOTE_CHAR": "jira2markdown.markup.text_effects.Emphasis.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس_TOKEN": "jira2markdown.markup.text_effects.Emphasis.TOKEN",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_END_QUOTE_CHAR": "jira2markdown.markup.text_effects.InlineQuote.END_QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_QUOTE_CHAR": "jira2markdown.markup.text_effects.InlineQuote.QUOTE_CHAR",
    "جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_TOKEN": "jira2markdown.markup.text_effects.InlineQuote.TOKEN",
}

IMPORT_MODULES = ['jira2markdown', 'jira2markdown.cli', 'jira2markdown.elements', 'jira2markdown.markup.advanced', 'jira2markdown.markup.base', 'jira2markdown.markup.headings', 'jira2markdown.markup.images', 'jira2markdown.markup.links', 'jira2markdown.markup.lists', 'jira2markdown.markup.tables', 'jira2markdown.markup.text_breaks', 'jira2markdown.markup.text_effects', 'jira2markdown.parser']
IMPORT_CHECK = r"(?<![\w.])(?:jira2markdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JIRA2MARKDOWN_HELP = [
    "# jira2markdown - مكتبة jira2markdown للغة APL",
]

_JIRA2MARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jira2markdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JIRA2MARKDOWN_CONSTS:
        return JIRA2MARKDOWN_CONSTS[word]
    if word in JIRA2MARKDOWN_FUNCS:
        return JIRA2MARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JIRA2MARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JIRA2MARKDOWN_TOKEN.sub(_jira2markdown_replace, text)
