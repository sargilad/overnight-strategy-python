# שיעור 1: טוענים נתונים ומוצאים ימי ירידה
# ------------------------------------------------
# השאלה הראשונה של עסקת הלילה:
# "האם QQQ ירד היום, ב-15:45, לעומת הסגירה של אתמול?"
#
# הרצה (מהתיקייה הראשית של הפרויקט):
#     python -m lessons.lesson1_down_days
#
# הלוגיקה עצמה נמצאת ב-overnight/signals.py, והבדיקות שלה ב-tests/test_signals.py

from overnight.signals import load_bars, daily_change

# 1. טוענים את הנרות לטבלה (DataFrame) ומפרקים כל זמן לתאריך ולשעה
bars = load_bars("data/qqq_15min_2026.csv")
print("כמה נרות יש בקובץ:", len(bars))
print(bars.head(3))
print()

# 2. שורה אחת לכל יום: המחיר ב-15:45, הסגירה של אתמול, ואחוז השינוי
days = daily_change(bars)
print(days.head(8).round(2))
print()

print("ימי מסחר:", days["change_pct"].notna().sum())
print("ימי ירידה ב-15:45:", days["is_down_day"].sum())

# תרגיל: הוסף כאן שורה שמדפיסה את יום הירידה הכי חד של 2026
# רמז: days.nsmallest(...)
