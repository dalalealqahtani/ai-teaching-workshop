---
name: blackboard-export-ar
description: Converts an Arabic question bank (table, Excel or chat) into a tab-delimited TXT file for Blackboard Ultra "Upload questions from file". Use when the user asks to export, upload or convert questions for Blackboard.
---

# تصدير بنك الأسئلة إلى Blackboard Ultra

## متى تُستخدم
حين يطلب الأستاذ تحويل أسئلة (من جدول أو ملف Excel أو من المحادثة) إلى ملف يُرفع في Blackboard Ultra عبر: Test ← + ← Upload questions from file.

## الخطوات
1. اقرأ الأسئلة وحدد نوع كل سؤال: اختيار من متعدد (MC)، صح أو خطأ (TF)، مقالي (ESS)، إكمال (FIB)، إجابة رقمية (NUM).
2. اكتب سطرًا واحدًا لكل سؤال، والحقول مفصولة بعلامة Tab حقيقية، لا مسافات.
3. الكلمات المفتاحية بالإنجليزية دائمًا حتى لو كانت الأسئلة بالعربية: MC وTF وESS وFIB وNUM، وcorrect وincorrect، وtrue وfalse.
4. لا تضع أسطرًا فارغة ولا علامات Tab داخل نص السؤال أو البديل.
5. احفظ الملف بترميز UTF-8 باسم blackboard-questions.txt، وأعطه للأستاذ للتنزيل.
6. إذا زاد عدد الأسئلة على 250، قسّمها على أكثر من ملف.
7. بعد الملف، اعرض جدولًا مختصرًا: رقم السؤال، النوع، الإجابة الصحيحة؛ ليراجعه الأستاذ قبل الرفع.

## الصيغة
```
MC<TAB>نص السؤال<TAB>البديل 1<TAB>correct<TAB>البديل 2<TAB>incorrect<TAB>البديل 3<TAB>incorrect
TF<TAB>نص السؤال<TAB>true
ESS<TAB>نص السؤال<TAB>الإجابة النموذجية
FIB<TAB>نص السؤال<TAB>الإجابة 1<TAB>الإجابة 2
NUM<TAB>نص السؤال<TAB>الإجابة<TAB>هامش الخطأ (اختياري)
```

## فحص قبل التسليم
- كل سطر يبدأ بنوع صحيح.
- كل سؤال MC فيه بديل واحد على الأقل متبوع بـcorrect.
- عدد الأسطر = عدد الأسئلة.
- لا بيانات طلاب في الملف.
