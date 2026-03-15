import random

def fruit_Hebrew():
    fsh = ["תפוח", "בננה", "תפוז", "אשכולית", "לימון", "ליים", "אננס", "מנגו", "פפאיה", "קיווי",
           "אגס", "אפרסק", "נקטרינה", "שזיף", "משמש", "דובדבן", "ענב", "תאנה", "רימון", "מלון",
           "אבטיח", "קנטלופ", "מלון דבש", "אוכמנית", "תות שדה", "פטל אדום", "פטל שחור", "חמוצית", "אגס קוצני",
           "פיטאיה", "פסיפלורה", "ליצ'י", "דוריאן", "קרמבולה", "גואבה", "ג'קפריוט", "לונגן", "רמבוטן", "תמר הינדי",
           "אגוז קוקוס", "אבוקדו", "תמר", "זית", "אפרסמון", "ספודילה", "תות עץ", "בויסן", "דומדמנית", "סמבוק",
           "חבוש", "קומקוואט", "אוגלי", "ג'בוטיקבה", "צ'רימויה", "גראבולה", "שסק", "אקי", "לחם פרי", "סלאק",
           "מאקי", "ענן", "פרי הפלא", "מלון קוצני", "אוכמנית אירופאית", "ברברית", "מדלר", "אשחר ים"]
    print(random.choice(fsh))

def fruit_English():
    fs = ["apple", "banana", "orange", "grapefruit", "lemon", "lime", "pineapple", "mango", "papaya", "kiwi",
          "pear", "peach", "nectarine", "plum", "apricot", "cherry", "grape", "fig", "pomegranate", "melon",
          "watermelon", "cantaloupe", "honeydew", "blueberry", "strawberry", "raspberry", "blackberry", "cranberry", "gooseberry",
          "dragon fruit", "passion fruit", "lychee", "durian", "starfruit", "guava", "jackfruit", "longan", "rambutan", "tamarind",
          "coconut", "avocado", "date", "olive", "persimmon", "sapodilla", "mulberry", "boysenberry", "currant", "elderberry",
          "quince", "kumquat", "ugli fruit", "jabuticaba", "cherimoya", "soursop", "loquat", "ackee", "breadfruit", "salak",
          "maqui berry", "cloudberry", "miracle fruit", "horned melon", "bilberry", "barberry", "medlar", "sea buckthorn"]
    print(random.choice(fs))

lang = input("Choose a language (Hebrew / English): ").lower()

if lang == "hebrew":
    fruit_Hebrew()
elif lang == "english":
    fruit_English()
else:
    print("Language not recognized.")
