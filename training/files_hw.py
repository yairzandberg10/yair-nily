with open(r"C:\Users\yairz\OneDrive\מסמכים\כללי\קידושין.txt", "r", encoding="utf-8") as gmara:
    content = gmara.read()
    print(content)
    lists = gmara.readlines()
    print(lists)
# שים לב לסגירת המירכאות אחרי ה-jpg
with open(r"C:\Users\yairz\OneDrive\תמונות\נוקיה\Gemini_Generated_Image_gzak8jgzak8jgzak.jpg", "rb") as yair_memir:
    content = yair_memir.read()
    print("הקובץ נפתח בהצלחה!")
import os

path = r"C:\Users\yairz\Videos\מומר\כל מיני\בכפר של אחמד הבן דוד.mp4"

# פקודה שאומרת לווינדוס: "תפתחי את הקובץ הזה עם התוכנה שאת מכירה"
os.startfile(path)
import cv2
print(f"OpenCV Version: {cv2.__version__}")
