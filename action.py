import text_to_speech
import speech_to_text
import webbrowser
import datetime
import weather

def action(data):
    if not data:
        text_to_speech.text_to_speech(
            "I did not hear anything, please try again"
        )
        return "No input"
    
    user_data = data.lower()

    if "what is your name" in user_data:
        text_to_speech.text_to_speech("My name is Virtual Assistant")
        return "My name is Virtual Assistant"

    elif "hello" in user_data or "hi" in user_data or "hey" in user_data:  # Fixed typo
        text_to_speech.text_to_speech("Hello, how can I help you?")
        return "Hello, how can I help you?"
    
    elif "good morning" in user_data:  # Fixed extra space
        text_to_speech.text_to_speech("Good morning!")
        return "Good morning!"

    elif "time now" in user_data or "what time" in user_data:
        current_time = datetime.datetime.now()
        time_str = f"{current_time.hour} hour and {current_time.minute} minutes"
        text_to_speech.text_to_speech(f"The time is {time_str}")
        return time_str

    elif "shut down" in user_data or "goodbye" in user_data:
        text_to_speech.text_to_speech("Goodbye sir")
        return "ok sir"

    elif "play music" in user_data:
        webbrowser.open("https://open.spotify.com/")
        text_to_speech.text_to_speech("Spotify is now ready for you")
        return "Spotify is now ready for you"

    elif "open youtube" in user_data:
        webbrowser.open("https://youtube.com/")  # Fixed URL
        text_to_speech.text_to_speech("YouTube is now ready for you")
        return "YouTube is now ready for you"

    elif "open google" in user_data:  # Fixed command
        webbrowser.open("https://google.com/")
        text_to_speech.text_to_speech("Google is now ready for you")
        return "Google is now ready for you"

    elif "open chatgpt" in user_data:
        webbrowser.open("https://chat.openai.com/")  # Updated URL
        text_to_speech.text_to_speech("ChatGPT is now ready for you")
        return "ChatGPT is now ready for you"

    elif "weather" in user_data:
        ans = weather.weather()
        text_to_speech.text_to_speech(ans)
        return ans

    else: 
        text_to_speech.text_to_speech("I am not able to understand, please try again")
        return "I am not able to understand, please try again"