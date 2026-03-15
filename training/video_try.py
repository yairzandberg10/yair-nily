import cv2

# 1. הנתיב לסרטון שלך (תוודא שהשם והסיומת מדויקים)
video_path = r"C:\Users\yairz\Videos\מומר\כל מיני\בכפר של אחמד הבן דוד.mp4"

# 2. טעינת הסרטון
cap = cv2.VideoCapture(video_path)

# בדיקה אם הקובץ באמת נפתח
if not cap.isOpened():
    print("שגיאה: לא מצליח למצוא או לפתוח את הסרטון. תבדוק את הנתיב!")
else:
    print("הסרטון מתחיל... לחץ על 'q' או Esc כדי לצאת.")

    # 3. לולאה שרצה על כל הפרימיים (התמונות) של הסרטון
    while cap.isOpened():
        ret, frame = cap.read()

        # אם הצלחנו לקרוא פריים (הסרטון לא נגמר)
        if ret:
            # הצגת הפריים בחלון בשם 'My Video Player'
            cv2.imshow('My Video Player', frame)
            key = cv2.waitKey(25)
            if key == ord('q') or key == 27:  # 27 הוא הקוד של מקש Esc
                break
            # מחכה 25 מילי-שניות. אם לחצת על 'q' (113) או Esc (27) - יוצא
            key = cv2.waitKey(25)
            if key == ord('q') or key == 27:
                break
        else:
            # הסרטון נגמר
            break



# 4. שחרור משאבים וסגירת חלונות
cap.release()
cv2.destroyAllWindows()
