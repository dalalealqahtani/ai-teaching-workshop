"""
excel_to_blackboard.py
يحوّل question-bank.xlsx (ورشة الذكاء الاصطناعي) إلى blackboard-questions.txt
بصيغة Upload questions from file في Blackboard Ultra.

الاستخدام:
    pip install openpyxl
    python excel_to_blackboard.py question-bank.xlsx blackboard-questions.txt
"""
import sys
import openpyxl

def convert(xlsx_path, txt_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb.active
    header = [c.value for c in ws[1]]
    col = {name: i for i, name in enumerate(header)}
    need = ["الرمز", "السؤال", "البديل 1", "البديل 2", "البديل 3", "البديل 4", "الإجابة الصحيحة"]
    missing = [n for n in need if n not in col]
    if missing:
        sys.exit(f"أعمدة ناقصة: {missing}")
    lines, errors = [], []
    for r, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        kind = (row[col["الرمز"]] or "").strip().upper()
        q = str(row[col["السؤال"]] or "").strip()
        ans = str(row[col["الإجابة الصحيحة"]] or "").strip()
        if not q:
            continue
        if "\t" in q or "\n" in q:
            errors.append(f"الصف {r}: نص السؤال فيه Tab أو سطر جديد"); continue
        if kind == "MC":
            opts = [str(row[col[f"البديل {k}"]] or "").strip() for k in range(1, 5)]
            opts = [o for o in opts if o]
            if ans not in opts:
                errors.append(f"الصف {r}: الإجابة الصحيحة ليست ضمن البدائل"); continue
            parts = ["MC", q]
            for o in opts:
                parts += [o, "correct" if o == ans else "incorrect"]
        elif kind == "TF":
            if ans not in ("صح", "خطأ"):
                errors.append(f"الصف {r}: إجابة صح/خطأ غير صحيحة"); continue
            parts = ["TF", q, "true" if ans == "صح" else "false"]
        elif kind == "ESS":
            parts = ["ESS", q, ans]
        else:
            errors.append(f"الصف {r}: نوع غير معروف {kind!r}"); continue
        lines.append("\t".join(parts))
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"كُتب {len(lines)} سؤالًا في {txt_path}")
    for e in errors:
        print("تنبيه:", e)
    if len(lines) > 250:
        print("تنبيه: أكثر من 250 سؤالًا؛ قسّم الملف قبل الرفع.")

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "question-bank.xlsx"
    dst = sys.argv[2] if len(sys.argv) > 2 else "blackboard-questions.txt"
    convert(src, dst)
