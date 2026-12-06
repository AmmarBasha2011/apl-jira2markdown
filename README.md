# مكتبة jira2markdown للغة APL

مكتبة jira2markdown للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jira2markdown`.

## التثبيت

```
عمار مكتبة تحميل jira2markdown
```

أو من داخل مشروعك:

```apl
استورد jira2markdown
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jira2markdown`، فلازم تكون متسطبة:

```
pip install jira2markdown
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 63، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيرا_2_ماركدون_بارسير_كونفيرت` | `jira2markdown.parser.convert` | دالة |
| `جيرا_2_ماركدون_كلي_مين` | `jira2markdown.cli.main` | دالة |
| `جيرا_2_ماركدون_ماركوب_أساس_مجرد_ماركوب` | `jira2markdown.markup.base.AbstractMarkup` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_بانيل` | `jira2markdown.markup.advanced.Panel` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_بانيل_اكتيون` | `jira2markdown.markup.advanced.Panel.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_كود` | `jira2markdown.markup.advanced.Code` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_كود_اكتيون` | `jira2markdown.markup.advanced.Code.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_نوفورمات` | `jira2markdown.markup.advanced.Noformat` | دالة |
| `جيرا_2_ماركدون_ماركوب_ادفانسيد_نوفورمات_اكتيون` | `jira2markdown.markup.advanced.Noformat.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_تابليس_تابل` | `jira2markdown.markup.tables.Table` | دالة |
| `جيرا_2_ماركدون_ماركوب_تابليس_تابل_اكتيون` | `jira2markdown.markup.tables.Table.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة` | `jira2markdown.markup.lists.List` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة_اكتيون` | `jira2markdown.markup.lists.List.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت` | `jira2markdown.markup.lists.ListIndent` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_بارس_يمبل` | `jira2markdown.markup.lists.ListIndent.parseImpl` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_حالة` | `jira2markdown.markup.lists.ListIndentState` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_قائمة_يندينت_حالة_ريسيت` | `jira2markdown.markup.lists.ListIndentState.reset` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_ورديريد_قائمة` | `jira2markdown.markup.lists.OrderedList` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_ونورديريد_قائمة` | `jira2markdown.markup.lists.UnorderedList` | دالة |
| `جيرا_2_ماركدون_ماركوب_ليستس_ونورديريد_قائمة_اكتيون` | `jira2markdown.markup.lists.UnorderedList.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_اتاتشمينت` | `jira2markdown.markup.links.Attachment` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_اتاتشمينت_اكتيون` | `jira2markdown.markup.links.Attachment.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_لينك` | `jira2markdown.markup.links.Link` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_لينك_اكتيون` | `jira2markdown.markup.links.Link.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_ميل_إلى` | `jira2markdown.markup.links.MailTo` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_ميل_إلى_اكتيون` | `jira2markdown.markup.links.MailTo.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_مينتيون` | `jira2markdown.markup.links.Mention` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_مينتيون_اكتيون` | `jira2markdown.markup.links.Mention.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_لينكس_ورل` | `jira2markdown.markup.links.Url` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_بريكس_رولير` | `jira2markdown.markup.text_breaks.Ruler` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_بريكس_سطر_بريك` | `jira2markdown.markup.text_breaks.LineBreak` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_بريكس_مداش` | `jira2markdown.markup.text_breaks.Mdash` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_بريكس_نداش` | `jira2markdown.markup.text_breaks.Ndash` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بلوك_كوت` | `jira2markdown.markup.text_effects.BlockQuote` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بلوك_كوت_اكتيون` | `jira2markdown.markup.text_effects.BlockQuote.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد` | `jira2markdown.markup.text_effects.Bold` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ` | `jira2markdown.markup.text_effects.Strikethrough` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_جلب_يجنور_يكسبر` | `jira2markdown.markup.text_effects.Strikethrough.get_ignore_expr` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت` | `jira2markdown.markup.text_effects.Subscript` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_جلب_يجنور_يكسبر` | `jira2markdown.markup.text_effects.Subscript.get_ignore_expr` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت` | `jira2markdown.markup.text_effects.Superscript` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_جلب_يجنور_يكسبر` | `jira2markdown.markup.text_effects.Superscript.get_ignore_expr` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوت` | `jira2markdown.markup.text_effects.Quote` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوت_اكتيون` | `jira2markdown.markup.text_effects.Quote.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت` | `jira2markdown.markup.text_effects.QuotedElement` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_اكتيون` | `jira2markdown.markup.text_effects.QuotedElement.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_جلب_يجنور_يكسبر` | `jira2markdown.markup.text_effects.QuotedElement.get_ignore_expr` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كولور` | `jira2markdown.markup.text_effects.Color` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كولور_اكتيون` | `jira2markdown.markup.text_effects.Color.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_مونوسباسيد` | `jira2markdown.markup.text_effects.Monospaced` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_مونوسباسيد_اكتيون` | `jira2markdown.markup.text_effects.Monospaced.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين` | `jira2markdown.markup.text_effects.Underline` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يسك_سبيسيال_تشارس` | `jira2markdown.markup.text_effects.EscSpecialChars` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس` | `jira2markdown.markup.text_effects.Emphasis` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت` | `jira2markdown.markup.text_effects.InlineQuote` | دالة |
| `جيرا_2_ماركدون_ماركوب_هيدينجس_هيدينجس` | `jira2markdown.markup.headings.Headings` | دالة |
| `جيرا_2_ماركدون_ماركوب_هيدينجس_هيدينجس_اكتيون` | `jira2markdown.markup.headings.Headings.action` | دالة |
| `جيرا_2_ماركدون_ماركوب_يماجيس_يماج` | `jira2markdown.markup.images.Image` | دالة |
| `جيرا_2_ماركدون_ماركوب_يماجيس_يماج_اكتيون` | `jira2markdown.markup.images.Image.action` | دالة |
| `جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس` | `jira2markdown.elements.MarkupElements` | دالة |
| `جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_أدرج_بعد` | `jira2markdown.elements.MarkupElements.insert_after` | دالة |
| `جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_ريبلاك` | `jira2markdown.elements.MarkupElements.replace` | دالة |
| `جيرا_2_ماركدون_يليمينتس_ماركوب_يليمينتس_يكسبر` | `jira2markdown.elements.MarkupElements.expr` | دالة |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Bold.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_بولد_TOKEN` | `jira2markdown.markup.text_effects.Bold.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Strikethrough.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ستريكيثراوغ_TOKEN` | `jira2markdown.markup.text_effects.Strikethrough.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_END_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Subscript.END_QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Subscript.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبسكريبت_TOKEN` | `jira2markdown.markup.text_effects.Subscript.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_END_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Superscript.END_QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Superscript.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_سوبيرسكريبت_TOKEN` | `jira2markdown.markup.text_effects.Superscript.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_END_QUOTE_CHAR` | `jira2markdown.markup.text_effects.QuotedElement.END_QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_QUOTE_CHAR` | `jira2markdown.markup.text_effects.QuotedElement.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_كوتيد_يليمينت_TOKEN` | `jira2markdown.markup.text_effects.QuotedElement.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_END_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Underline.END_QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Underline.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ونديرلين_TOKEN` | `jira2markdown.markup.text_effects.Underline.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس_QUOTE_CHAR` | `jira2markdown.markup.text_effects.Emphasis.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_يمفاسيس_TOKEN` | `jira2markdown.markup.text_effects.Emphasis.TOKEN` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_END_QUOTE_CHAR` | `jira2markdown.markup.text_effects.InlineQuote.END_QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_QUOTE_CHAR` | `jira2markdown.markup.text_effects.InlineQuote.QUOTE_CHAR` | ثابت |
| `جيرا_2_ماركدون_ماركوب_نص_يفيكتس_ينلين_كوت_TOKEN` | `jira2markdown.markup.text_effects.InlineQuote.TOKEN` | ثابت |
