# **תרגילים: מה זה Backend ו-HTTP**

**מצגת 37 · מה זה Backend ו-HTTP (Backend and HTTP)**

שאלות הבנה על החומר של המצגת — בלי קוד.

# **תרגיל 1: מי עושה מה?**

לכל פעולה — האם היא קורית ב-Client, ב-Server או ב-Database?

1\. המשתמש לוחץ על כפתור "הירשם".

Client

2\. בדיקה שהאימייל עוד לא רשום.

Server queries the database for it to decide in the server



3\. שמירת הסטודנט החדש לטווח ארוך.

Database

4\. הצגת ההודעה "נרשמת בהצלחה".

Client

5\. החלטה איזה Status Code להחזיר.
 

Server
# **תרגיל 2: Endpoints**

כתבו את חמשת ה-Endpoints של API לניהול **מוצרים** (/products): רשימה, מוצר אחד, יצירה, עדכון ומחיקה. לכל אחד — Method, נ

For list of porducts: Path: (/products), Method: Get , Description: returns the list of all products, one product: path:(/get-product),

Method : Get, Description: gets a specific product via the id added in the query paramater. For adding a product: Path: (/add-product), Method: Post, Description: adds a product to the product list. Update product: Path (/update-product), Method: Put, Decription, updates a product via the id added in the query paramater. Delete a product: Path: (f/delete-product), Method: Delete, desciption: deletes a product via the id passed in the query parameter.
# **תרגיל 3: לקרוא תשובה של API**

שרת החזיר את התשובה הבאה:

| HTTP/1.1 200 OK Content-Type: application/json   {"login": "octocat", "name": "The Octocat", "public\_repos": 8, "blog": null} |
| :---- |

1\. האם הבקשה הצליחה? איך יודעים?

Yes, 200 Ok means success

2\. באיזה פורמט הנתונים, ואיך יודעים?

JSON via the Content type header

3\. מה השם של המשתמש, וכמה repositories יש לו?

The Octocat, 8

4\. מה המשמעות של null?

The user has no blogs

# **תרגיל 4: CRUD ↔ Methods**

התאימו כל פעולת CRUD ל-HTTP Method, ולקוד התשובה המתאים כשהיא מצליחה.

| Create, 201 , Post


    Read, 200 Get
        Update, 200 or 204 PUt
        Delete 200 or 204, Delete
| :---- |

# **תרגיל 5: איזה קוד להחזיר?**

לכל מקרה — איזה Status Code השרת צריך להחזיר?

1\. נוצר סטודנט חדש.

201

2\. ביקשו את סטודנט 99, והוא לא קיים.

404

3\. ניסו ליצור סטודנט עם אימייל שכבר רשום.

412

4\. נמחק סטודנט — ואין מה להחזיר.

404 or 410


5\. שלחו גיל 7, אבל גיל מינימלי הוא 16

412

6\. השרת קרס בגלל באג בקוד.

500