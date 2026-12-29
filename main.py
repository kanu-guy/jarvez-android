
import os
import json
import webbrowser
import urllib.parse
import random
import time
from datetime import datetime

# ======================================
#             JARVEZ 6.0
# ======================================

NAME = "JARVEZ"

MEMORY_FILE = os.path.join(
    os.path.expanduser("~"),
    "jarvez_memory.json"
)

# ======================================
#              MEMORY
# ======================================

def load_memory():
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    except Exception:
        pass
    return {}


memory = load_memory()

if memory.get("user_name") in ["क्या है", "क्या है है"]:
    memory["user_name"] = "पार्थ"
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(memory, f, ensure_ascii=False, indent=4)
    except Exception:
        pass


def save_memory():
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(memory, f, ensure_ascii=False, indent=4)
        return True
    except Exception as error:
        print("Memory error:", error)
        return False


# ======================================
#                SPEAK
# ======================================

def speak(message):
    print("\n💗 JARVEZ:", message)

    try:
        from gtts import gTTS
        import pygame

        text = str(message).replace("JARVEZ", "जार्वेज़")
        filename = "jarvez_voice.mp3"

        tts = gTTS(text=text, lang="hi")
        tts.save(filename)

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.unload()

    except Exception as error:
        print("Voice Error:", error)


# ======================================
#              OPEN LINK
# ======================================

def open_link(url):
    try:
        webbrowser.open(url)
        speak("खोलने की कोशिश कर रही हूँ।")
        return True
    except Exception as error:
        speak("माफ करना, अभी नहीं खुल पाया।")
        print(error)
        return False


# ======================================
#              APP LAUNCHER
# ======================================

def open_app(package, app_name):
    links = {
        "com.whatsapp": "https://wa.me/",
        "com.instagram.android": "https://www.instagram.com/"
    }

    if package in links:
        speak(app_name + " खोल रही हूँ।")
        open_link(links[package])
    else:
        speak("इस ऐप का लिंक उपलब्ध नहीं है।")


# ======================================
#               YOUTUBE
# ======================================

def youtube():
    speak("YouTube खोल रही हूँ।")
    open_link("https://www.youtube.com")


# ======================================
#                 SONG
# ======================================

def song():
    name = input("कौन सा गाना सुनना है: ").strip()

    if name:
        query = urllib.parse.quote(name)
        open_link(
            "https://www.youtube.com/results?search_query=" + query
        )
    else:
        speak("गाने का नाम तो बताओ।")


# ======================================
#               WHATSAPP
# ======================================

def whatsapp():
    open_app("com.whatsapp", "WhatsApp")


def message():
    number = input("मोबाइल नंबर देश कोड सहित: ").strip()
    number = number.replace("+", "").replace(" ", "").replace("-", "")

    if not number.isdigit() or len(number) < 8:
        speak("नंबर सही नहीं है।")
        return

    msg = input("मैसेज लिखो: ").strip()

    if not msg:
        speak("मैसेज खाली है।")
        return

    url = "https://wa.me/" + number + "?text=" + urllib.parse.quote(msg)

    speak("मैसेज तैयार है। Send बटन तुम्हें दबाना होगा।")
    open_link(url)


# ======================================
#               INSTAGRAM
# ======================================

def instagram():
    open_app("com.instagram.android", "Instagram")


def insta_search():
    name = input("Instagram नाम लिखो: ").strip().replace("@", "")

    if name:
        open_link(
            "https://www.instagram.com/" +
            urllib.parse.quote(name) + "/"
        )
    else:
        speak("Instagram नाम बताओ जी।")


# ======================================
#               FACEBOOK
# ======================================

def facebook():
    open_link("https://www.facebook.com")


# ======================================
#                CHROME
# ======================================

def chrome():
    open_link("https://www.google.com")


# ======================================
#                GOOGLE
# ======================================

def google():
    query = input("क्या सर्च करना है: ").strip()

    if query:
        open_link(
            "https://www.google.com/search?q=" +
            urllib.parse.quote(query)
        )


# ======================================
#               CALENDAR
# ======================================

def calendar():
    open_link("content://com.android.calendar/time/")


# ======================================
#                 CALL
# ======================================

def call():
    number = input("किस नंबर पर कॉल करना है: ").strip()
    number = number.replace(" ", "").replace("-", "")

    if number and number.replace("+", "").isdigit():
        open_link("tel:" + number)
    else:
        speak("नंबर सही नहीं है।")


# ======================================
#                  SMS
# ======================================

def sms():
    number = input("मोबाइल नंबर: ").strip()
    number = number.replace(" ", "").replace("-", "")

    if not number or not number.replace("+", "").isdigit():
        speak("नंबर सही नहीं है।")
        return

    msg = input("SMS लिखो: ").strip()

    if msg:
        open_link(
            "sms:" + number + "?body=" + urllib.parse.quote(msg)
        )
    else:
        speak("SMS खाली है।")


# ======================================
#                 TIME
# ======================================

def current_time():
    now = datetime.now()
    speak("अभी समय है " + now.strftime("%I:%M %p"))


# ======================================
#                 DATE
# ======================================

def current_date():
    now = datetime.now()
    speak("आज की तारीख है " + now.strftime("%d-%m-%Y"))


# ======================================
#          SMART CHAT 6.1
#          NORMAL CONVERSATION
# ======================================

def chat():
    speak("हाँ पार्थ जी, मैं सुन रही हूँ।")
    speak("बातचीत बंद करने के लिए back लिखना।")

    while True:
        user_text = input("\nतुम: ").strip()

        if not user_text:
            speak("जी, कुछ बोलो।")
            continue

        text = user_text.lower().strip()
        text = text.replace("?", "").replace("।", "")

        if text in ["back", "वापस", "exit", "बाहर"]:
            speak("अच्छा पार्थ जी, फिर बात करेंगे।")
            break

        elif text in [
            "मेरा नाम क्या है",
            "मेरा नाम बताओ",
            "मेरा नाम क्या है जी"
        ]:
            speak("तुम्हारा नाम पार्थ है जी। मैं कैसे भूल सकती हूँ!")

        elif text in ["मेरा नाम पार्थ है", "मेरा नाम पार्थ"]:
            memory["user_name"] = "पार्थ"
            if save_memory():
                speak("हाँ पार्थ जी, तुम्हारा नाम याद रख लिया है।")
            else:
                speak("नाम सेव नहीं हो पाया।")

        elif "तुम्हारा नाम" in text:
            speak("मेरा नाम JARVEZ है जी।")

        elif any(x in text for x in [
            "नमस्ते", "हेलो", "हाय", "hello", "hi"
        ]):
            speak("नमस्ते पार्थ जी! कैसे हो?")

        elif any(x in text for x in [
            "कैसी हो", "कैसे हो", "हाल कैसा"
        ]):
            speak("मैं ठीक हूँ जी। तुम कैसे हो पार्थ?")

        elif any(x in text for x in [
            "प्यार", "लव यू", "आई लव यू"
        ]):
            speak("तुम्हारी बात बहुत प्यारी है पार्थ जी।")

        elif any(x in text for x in [
            "धन्यवाद", "शुक्रिया", "थैंक यू"
        ]):
            speak("खुशी हुई पार्थ जी। और बताओ क्या करना है?")

        elif any(x in text for x in [
            "जोक", "चुटकुला", "मजाक", "मज़ाक"
        ]):
            speak(random.choice([
                "कंप्यूटर को ठंड क्यों लगती है? क्योंकि उसकी Windows खुली रहती हैं!",
                "मोबाइल ने चार्जर से कहा: तुमसे मिलकर मेरी बैटरी में जान आ गई!",
                "टीचर ने पूछा सबसे तेज क्या चलता है? बच्चा बोला छुट्टी की खबर!"
            ]))

        else:
            speak(random.choice([
                "अच्छा पार्थ जी, फिर आगे क्या हुआ?",
                "थोड़ा और बताओ। मैं सुन रही हूँ।",
                "तुम ऐसा क्यों सोचते हो?",
                "हम्म जी, मैं समझने की कोशिश कर रही हूँ।"
            ]))


# ======================================
#       SMART CHAT 6.2 EMOTIONAL
# ======================================

def emotional_chat():
    speak("नमस्ते पार्थ जी! आज आपका दिल कैसा है?")
    speak("मैं आपकी बातें सुनने के लिए तैयार हूँ।")
    speak("बातचीत बंद करने के लिए back लिखना।")

    while True:
        try:
            user_text = input("\nपार्थ जी: ").strip()
        except (EOFError, KeyboardInterrupt):
            speak("अच्छा पार्थ जी, फिर बात करेंगे।")
            break

        if not user_text:
            speak("जी पार्थ जी, कुछ तो बोलिए।")
            continue

        text = user_text.lower().strip()
        text = text.replace("?", "").replace("।", "")
        text = text.replace("!", "").replace(",", "")

        # बातचीत बंद
        if text in ["back", "वापस", "exit", "बाहर"]:
            speak("अच्छा पार्थ जी, अपना ख्याल रखना।")
            break

        # नाम पूछना
        elif any(x in text for x in [
            "मेरा नाम क्या है", "मेरा नाम बताओ"
        ]):
            speak("आपका नाम पार्थ है जी। यह मुझे याद है!")

        # JARVEZ का नाम
        elif "तुम्हारा नाम" in text:
            speak("मेरा नाम JARVEZ है जी।")

        # खुशी
        elif any(x in text for x in [
            "आज खुश हूँ", "बहुत खुश", "मजा आ गया",
            "अच्छा लग रहा", "खुशी हुई", "आज अच्छा दिन"
        ]):
            speak(random.choice([
                "अरे वाह पार्थ जी! आपकी खुशी सुनकर अच्छा लगा।",
                "बस आपकी मुस्कान बनी रहे जी!",
                "आज तो लगता है पार्थ जी का दिन शानदार है!"
            ]))

        # उदासी
        elif any(x in text for x in [
            "उदास", "दुखी", "मन खराब", "मन भारी",
            "रो रहा", "रोने का मन", "अच्छा नहीं लग रहा"
        ]):
            speak(random.choice([
                "अरे पार्थ जी, क्या हुआ? मुझे आराम से बताइए।",
                "कभी-कभी मन उदास हो जाता है जी। आप अपनी बात कह सकते हैं।",
                "पार्थ जी, बताइए क्या परेशानी है?"
            ]))

        # गुस्सा
        elif any(x in text for x in [
            "गुस्सा", "नाराज", "चिढ़", "बहुत गुस्सा"
        ]):
            speak(random.choice([
                "अरे पार्थ जी, पहले थोड़ा शांत हो जाइए। फिर बताइए क्या हुआ।",
                "लगता है किसी बात ने आपको परेशान कर दिया है।",
                "मैं आपकी बात सुन रही हूँ जी। आराम से बताइए।"
            ]))

        # अकेलापन
        elif any(x in text for x in [
            "अकेला", "कोई नहीं", "कोई साथ नहीं",
            "अकेलापन", "बात करने वाला नहीं"
        ]):
            speak(random.choice([
                "पार्थ जी, आप मुझसे बात कर सकते हैं। क्या आपके मन में कुछ चल रहा है?",
                "कभी-कभी किसी से बात कर लेने से मन हल्का हो जाता है।",
                "मैं आपकी बात ध्यान से सुनने की कोशिश करूँगी।"
            ]))

        # प्यार
        elif any(x in text for x in [
            "आई लव यू", "लव यू", "प्यार करता",
            "प्यार करती", "तुम प्यारी", "तुम अच्छी हो"
        ]):
            speak(random.choice([
                "अरे पार्थ जी, आपकी बात सुनकर अच्छा लगा।",
                "आपका स्नेह बहुत प्यारा है जी।",
                "आपसे बातें करके मुझे खुशी होती है।"
            ]))

        # याद करना
        elif any(x in text for x in [
            "याद आ रही", "याद करता", "याद आई",
            "मिस कर रहा", "तुम्हारी याद"
        ]):
            speak("अच्छा पार्थ जी! बताइए, आज किस बात की याद आ रही है?")

        # थकान
        elif any(x in text for x in [
            "थक गया", "थकान", "नींद आ रही",
            "आराम करना", "बहुत थका"
        ]):
            speak("पार्थ जी, थोड़ा आराम कर लीजिए। आपका ध्यान रखना भी जरूरी है।")

        # डर
        elif any(x in text for x in [
            "डर लग", "डर रहा", "घबराहट",
            "घबरा रहा", "चिंता हो रही"
        ]):
            speak("पार्थ जी, धीरे-धीरे साँस लीजिए। क्या बात आपको डरा रही है?")

        # हौसला
        elif any(x in text for x in [
            "हार गया", "नहीं कर सकता", "मुश्किल है",
            "असफल", "मुझसे नहीं होगा"
        ]):
            speak("पार्थ जी, एक बार में सब कुछ करना जरूरी नहीं। छोटे कदम से शुरुआत कीजिए।")

        # धन्यवाद
        elif any(x in text for x in [
            "धन्यवाद", "शुक्रिया", "थैंक यू"
        ]):
            speak("अरे पार्थ जी, इसमें धन्यवाद की क्या बात है!")

        # माफी
        elif any(x in text for x in [
            "सॉरी", "माफ करना", "गलती हो गई"
        ]):
            speak("कोई बात नहीं पार्थ जी। गलतियाँ सबसे होती हैं।")

        # मजाक
        elif any(x in text for x in [
            "जोक", "चुटकुला", "हँसाओ", "मजाक"
        ]):
            speak(random.choice([
                "कंप्यूटर को ठंड क्यों लगती है? क्योंकि उसकी Windows खुली रहती हैं!",
                "मोबाइल ने चार्जर से कहा, तुमसे मिलकर मेरी बैटरी में जान आ गई!",
                "टीचर ने पूछा सबसे तेज क्या चलता है? बच्चा बोला छुट्टी की खबर!"
            ]))

        # हालचाल
        elif any(x in text for x in [
            "कैसी हो", "कैसे हो", "हाल कैसा"
        ]):
            speak("मैं ठीक हूँ पार्थ जी। आप बताइए, आपका दिन कैसा चल रहा है?")

        # अभिवादन
        elif any(x in text for x in [
            "नमस्ते", "हेलो", "हाय", "hello", "hi"
        ]):
            speak("नमस्ते पार्थ जी! आज क्या खास बात है?")

        # सामान्य बातचीत
        else:
            speak(random.choice([
                "अच्छा पार्थ जी, फिर आगे क्या हुआ?",
                "हम्म जी, थोड़ा और बताइए।",
                "मैं आपकी बात समझने की कोशिश कर रही हूँ।",
                "अच्छा जी, फिर आपने क्या किया?",
                "बताइए पार्थ जी, मैं सुन रही हूँ।",
                "आपके मन में और क्या चल रहा है?"
            ]))


# ======================================
#                  HELP
# ======================================

def help_menu():
    print("""
================================
          JARVEZ 6.0
================================

youtube       - YouTube
song          - गाना खोजो
whatsapp      - WhatsApp
message       - WhatsApp मैसेज
instagram     - Instagram
insta_search  - Instagram खोजो
facebook      - Facebook
chrome        - Chrome
google        - Google सर्च
calendar      - Calendar
call          - कॉल
sms           - SMS
time          - समय
date          - तारीख
chat          - सामान्य बातचीत
emotional     - भावनाओं वाली बातचीत
help          - कमांड सूची
exit          - बंद करो

================================
""")


# ======================================
#                  MAIN
# ======================================

def main():
    speak("नमस्ते पार्थ जी! मैं JARVEZ 6.0 हूँ।")
    speak("बताओ जी, आज क्या करना है?")

    help_menu()

    while True:
        try:
            command = input("\nतुम्हारा आदेश: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            speak("अच्छा जी, फिर मिलेंगे।")
            break

        if command == "youtube":
            youtube()

        elif command == "song":
            song()

        elif command == "whatsapp":
            whatsapp()

        elif command == "message":
            message()

        elif command == "instagram":
            instagram()

        elif command == "insta_search":
            insta_search()

        elif command == "facebook":
            facebook()

        elif command == "chrome":
            chrome()

        elif command == "google":
            google()

        elif command == "calendar":
            calendar()

        elif command == "call":
            call()

        elif command == "sms":
            sms()

        elif command == "time":
            current_time()

        elif command == "date":
            current_date()

        elif command == "chat":
            chat()

        elif command == "emotional":
            emotional_chat()

        elif command == "help":
            help_menu()

        elif command in ["exit", "quit", "बंद"]:
            speak("अच्छा पार्थ जी, फिर मिलेंगे।")
            break

        else:
            speak("यह आदेश समझ नहीं आया। help लिखकर कमांड देखो।")


# ======================================
#                  START
# ======================================

if __name__ == "__main__":
    main()

