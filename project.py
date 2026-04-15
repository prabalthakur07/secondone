import geocoder
import smtplib
import speech_recognition as sr
from email.message import EmailMessage

def get_location():
    print("📍 Please ensure your device/location services are turned ON.")
    input("Press Enter when ready to fetch your location...")

    try:
        g = geocoder.ip('me')
        if g.ok and g.latlng:
            print(f"\n📍 Detected location: {g.city}, {g.state}, {g.country}")
            confirm = input("Is this location correct? (yes/no): ").strip().lower()
            if confirm == "yes":
                return f"{g.city}, {g.state}, {g.country} - Latitude: {g.latlng[0]}, Longitude: {g.latlng[1]}"
        
        print("\n⚠ Location detection failed or was incorrect. Please enter your location manually.")
        city = input("City: ")
        state = input("State: ")
        country = input("Country: ")
        return f"{city}, {state}, {country}"

    except Exception as e:
        return f"Error fetching location: {str(e)}"

def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Please speak your emergency message now...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print(f"🗣 You said: {text}")
            return text
        except sr.UnknownValueError:
            print("❌ Sorry, I couldn't understand the audio.")
            return input("Please type your emergency message: ")
        except sr.RequestError:
            print("❌ Could not connect to the voice recognition service.")
            return input("Please type your emergency message: ")

def send_alert_email(user_name, user_message, location, to_email):
    msg = EmailMessage()
    msg['Subject'] = f"🚨 Emergency Help Request from {user_name}"
    msg['From'] = "your_email@gmail.com"
    msg['To'] = to_email

    msg.set_content(f"""
    URGENT HELP REQUEST

    Name: {user_name}
    Message: {user_message}
    Location: {location}

    Please respond as soon as possible.
    """)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('your_email@gmail.com', 'your_16_char_app_password')
            smtp.send_message(msg)
            print("\n✅ Emergency alert sent successfully!")
            print("🚑 Help is on the way. Please stay safe and calm.")
    except Exception as e:
        print("\n❌ Failed to send the emergency alert.")
        print("📡 Check your email credentials or internet connection.")
        print("⏳ Meanwhile, stay safe and try to call local emergency services.")

def ai_help():
    print("🔔 Hello, I am your AI Emergency Assistant.")
    name = input("Please enter your name: ")

    use_voice = input("Do you want to speak your emergency message? (yes/no): ").strip().lower()
    if use_voice == "yes":
        message = get_voice_input()
    else:
        message = input("Please describe your emergency: ")

    location = get_location()
    print(f"\n📍 Location to be included in the alert: {location}")

    confirmation = input("\nDo you want to send this emergency alert? (yes/no): ").strip().lower()
    if confirmation == "yes":
        recipient_email = "rescue_team@example.com"
        send_alert_email(name, message, location, recipient_email)
    else:
        print("\n❗ Emergency alert cancelled. Stay safe!")

if __name__ == "__main__":
    ai_help()
