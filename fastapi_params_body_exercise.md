# **תרגילים: פרמטרים ו-Body**

**מצגת 40 · פרמטרים ו-Body (FastAPI Params)**

התרגילים מבוססים רק על מה שנלמד במצגת הזו ובמצגות שלפניה.

# **תרגיל 1: Path Parameter עם Type Hint**

כתבו API עם רשימת סטודנטים בזיכרון (מילונים עם id, name, age, city), ו-Route GET /students/{student\_id} שמחזיר את הסטודנט, או 404 עם detail של "student not found".

1\. מה יקרה בבקשה GET /students/abc?

# **תרגיל 2: Query Parameters**

הוסיפו Route GET /students שמקבל Query Parameter אופציונלי city (ברירת מחדל None), ומחזיר רק את הסטודנטים מהעיר הזו — או את כולם אם לא נשלחה עיר.

# **תרגיל 3: POST עם Body**

הוסיפו מודל Pydantic בשם StudentIn (name, age, city) ו-Route POST /students שמחזיר 201, נותן לסטודנט id חדש ומוסיף אותו לרשימה. גיל מתחת ל-16 → 400\.

# **תרגיל 4: 422 מול 400**

1\. מה ההבדל בין 422 ל-400 ב-FastAPI? מי מחזיר כל אחד?

2\. לכל בקשה — איזה קוד יחזור?

| POST /students  {"name": "Noa", "age": "abc", "city": "Eilat"} POST /students  {"name": "Noa", "age": 10, "city": "Eilat"} POST /students  {"name": "Noa", "city": "Eilat"} |
| :---- |

# **תרגיל 5: סטטיסטיקה**

הוסיפו Route GET /students/stats שמחזיר את מספר הסטודנטים ואת הגיל הממוצע (מעוגל לספרה אחת). איפה צריך להגדיר אותו ביחס ל-GET /students/{student\_id}, ולמה?