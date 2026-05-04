from gtts import gTTS
ad=gTTS(text="Hello, I am your assistant. How can I help you?", lang='en')
ad.save("welcome.mp3")  