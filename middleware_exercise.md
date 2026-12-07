# **תרגילים: קוד שרץ על כל בקשה**

**מצגת 41 · קוד שרץ על כל בקשה (Middleware)**

התרגילים מבוססים רק על מה שנלמד במצגת הזו ובמצגות שלפניה.

# **תרגיל 1: מה רץ קודם?**

| @app.middleware("http") async def trace(request: Request, call\_next):     print("before", request.method, request.url.path)     response \= await call\_next(request)     print("after", response.status\_code)     return response     @app.get("/hello") def hello():     print("inside the route")     return {"message": "hi"} |
| :---- |

שולחים GET /hello. מה יודפס, ובאיזה סדר? ומה יודפס עבור GET /nothing, נתיב שלא קיים?

# **תרגיל 2: לוג לכל בקשה**

כתבו Middleware בשם log\_requests שרושם ללוג, ברמת INFO, שורה לכל בקשה: ה-Method, הנתיב וקוד התשובה — בפורמט שבפלט הצפוי.

השתמשו באפליקציה הקטנה הזו: רשימה עם סטודנט אחד, GET /students ו-GET /students/{student\_id} (שמחזיר 404 לסטודנט שלא קיים). את הלוג מגדירים כך שהשורות יודפסו למסך:

| logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout) logging.getLogger("httpx").setLevel(logging.WARNING)   \# hide the test client's own log lines   students \= \[{"id": 1, "name": "Dana"}\] |
| :---- |

כדי לבדוק בלי להריץ שרת, שולחים את שלוש הבקשות עם TestClient של FastAPI — כלי ששולח בקשות ישר לאפליקציה מתוך קוד Python:

| from fastapi.testclient import TestClient   client \= TestClient(app) client.get("/students") client.get("/students/1") client.get("/students/99") |
| :---- |

**פלט צפוי:**

| INFO GET /students \-\> 200 INFO GET /students/1 \-\> 200 INFO GET /students/99 \-\> 404 |
| :---- |

# **תרגיל 3: Header עם זמן הטיפול**

כתבו Middleware שמודד כמה זמן לקח לטפל בבקשה, ומוסיף לתשובה Header בשם X-Process-Time עם הזמן במילישניות. באפליקציה יש Route אחד, GET / שמחזיר {"message": "hello"}.

בדקו שה-Header מגיע — שולחים בקשה עם TestClient (כלי ששולח בקשות ישר לאפליקציה מתוך קוד Python) ובודקים את ה-Headers של התשובה:

| from fastapi.testclient import TestClient   client \= TestClient(app) response \= client.get("/") print(response.status\_code) print("Has X-Process-Time:", "x-process-time" in response.headers) |
| :---- |

**פלט צפוי:**

| 200 Has X-Process-Time: True |
| :---- |

# **תרגיל 4: async ו-await**

| @app.middleware("http") async def log\_requests(request: Request, call\_next):     start \= time.time()     response \= await call\_next(request)     ms \= round((time.time() \- start) \* 1000, 1\)     logging.info(request.url.path \+ " (" \+ str(ms) \+ " ms)")     return response |
| :---- |

1\. מה עושה השורה response \= await call\_next(request)? הסבירו עם אנלוגיית המלצר והמטבח.

2\. מה השרת עושה בזמן ש-await מחכה?

3\. למה הפונקציה מוגדרת עם async def ולא עם def?

4\. האם גם ה-Routes שלנו (list\_students, get\_student) צריכים להיות async def?

# **תרגיל 5: מה לא בסדר?**

| @app.middleware("http") def log\_requests(request: Request, call\_next):     response \= call\_next(request)     logging.info(request.url.path) |
| :---- |

מצאו שלוש בעיות. ומתי **לא** נכון להשתמש ב-Middleware?