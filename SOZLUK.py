meme_sozlugu = {
    "CRINGE": "Garip ya da utandırıcı bir şey",
    "LOL": "Komik bir şeye verilen cevap",
    "ROFL": "ROFL bir şakaya karşılıktır, LOL gibidir",
    "LMAO": "Çok gülmek, kahkaha atmak",
    "OMG": "Şaşkınlık veya hayret ifadesi",
    "WTF": "Ne oluyor böyle? şaşkınlık/öfke",
    "BRB": "Birazdan döneceğim",
    "IDK": "Bilmiyorum",
    "SMH": "Kafa sallamak, hayal kırıklığı",
    "TBH": "Dürüst olmak gerekirse",
    "FTW": "Kazanan için, süper bir şey",
    "GG": "Good Game, oyunun sonunda tebrik",
    "NOOB": "Acemi, deneyimsiz kişi",
    "AFK": "Klavye başında değil",
    "NSFW": "İş ortamında uygun olmayan içerik",
    "BFF": "En iyi arkadaş",
    "ICYMI": "Görmediysen, kaçırdıysan",
    "IMO": "Bence",
    "IMHO": "Alçakgönüllü fikrimce",
    "JK": "Şaka yapıyorum",
    "TLDR": "Çok uzun, okumadım",
    "SUS": "Şüpheli, Among Us’tan gelen tabir",
    "SALTY": "Alıngan ya da sinirli",
    "BAE": "Sevgili, çok değerli biri",
         }

word = input("Bilmediğiniz kelimeyi giriniz: ")
if word in meme_sozlugu.keys():
    print(meme_sozlugu[word])
else:
    print("Bu kelime sözlükte yok.")
