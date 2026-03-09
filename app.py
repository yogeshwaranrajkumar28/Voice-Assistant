from flask import Flask, render_template, request, jsonify
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes

app = Flask(__name__)

def speak(text):
    print(f"Assistant: {text}")
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except:
        pass

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def process_command():
    query = request.form["command"].lower()

    if 'wikipedia' in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "")
        try:
            result = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia: " + result)
            return jsonify({"response": result})
        except:
            response = "Sorry, I couldn't find anything."
            speak(response)
            return jsonify({"response": response})

    elif 'open youtube' in query:
        speak("Opening YouTube...")
        webbrowser.open("https://www.youtube.com/")
        return jsonify({"response": "Opened YouTube"})

    elif 'open google' in query:
        speak("Opening Google...")
        webbrowser.open("https://www.google.com/")
        return jsonify({"response": "Opened Google"})

    elif 'time' in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        response = f"The current time is {strTime}"
        speak(response)
        return jsonify({"response": response})

    elif 'joke' in query:
        joke = pyjokes.get_joke()
        speak(joke)
        return jsonify({"response": joke})

    elif 'exit' in query or 'bye' in query:
        response = "Goodbye! Have a nice day!"
        speak(response)
        return jsonify({"response": response})

    else:
        response = "Sorry, I didn't understand that."
        speak(response)
        return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
