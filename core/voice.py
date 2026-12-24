# ============================================================
# AURIX - VOICE ENGINE
# File: core/voice.py
# ============================================================

import sys
import time
import subprocess


# ============================================================
# PY AUDIO WPATCH
# ============================================================
# SpeechRecognition's Microphone class expects a module named
# "pyaudio". Register PyAudioWPatch BEFORE importing it.

try:
    import pyaudiowpatch as pyaudio
    sys.modules["pyaudio"] = pyaudio

except Exception as error:
    pyaudio = None
    print("PyAudioWPatch error:", error)


import speech_recognition as sr


# ============================================================
# VOICE ENGINE
# ============================================================

class VoiceEngine:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.microphone = None
        self.microphone_index = None

        # Recognition settings
        self.recognizer.pause_threshold = 0.8
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.5

        # Default energy threshold
        self.recognizer.energy_threshold = 300

        print()
        print("=" * 50)
        print("VOICE ENGINE INITIALIZED")
        print("=" * 50)


    # ========================================================
    # TEXT TO SPEECH
    # ========================================================

    def speak(self, text):

        if not text:
            return

        print("Aurix:", text)

        try:

            # Windows built-in SpeechSynthesizer
            command = (
                "Add-Type -AssemblyName System.Speech; "
                "$v=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                "$v.Volume=100; "
                "$v.Rate=0; "
                f"$v.Speak('{self.escape_powershell(text)}'); "
                "$v.Dispose()"
            )

            subprocess.run(
                [
                    "powershell.exe",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    command
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

        except Exception as error:

            print("Speech error:", error)


    # ========================================================
    # ESCAPE POWERSHELL TEXT
    # ========================================================

    def escape_powershell(self, text):

        return str(text).replace("'", "''")


    # ========================================================
    # MICROPHONE SETUP
    # ========================================================

    def setup_microphone(self):

        print()
        print("=" * 50)
        print("MICROPHONE DETECTION")
        print("=" * 50)

        if pyaudio is None:

            print("PyAudioWPatch is not available.")

            return False

        try:

            microphones = []

            with pyaudio.PyAudio() as audio:

                device_count = audio.get_device_count()

                print()
                print("Available audio devices:")

                for index in range(device_count):

                    try:

                        info = audio.get_device_info_by_index(index)

                        name = info.get("name", "")
                        max_input = info.get(
                            "maxInputChannels",
                            0
                        )

                        print(
                            f"{index} : {name}"
                        )

                        if max_input > 0:

                            microphones.append(
                                (index, name)
                            )

                    except Exception:
                        continue

            if not microphones:

                print("No microphone found.")

                return False


            # =================================================
            # PREFER PHYSICAL MICROPHONE
            # =================================================

            selected = None

            preferred_words = [
                "microphone array",
                "intel",
                "smart sound",
                "microphone"
            ]

            for index, name in microphones:

                name_lower = name.lower()

                for word in preferred_words:

                    if word in name_lower:

                        selected = (
                            index,
                            name
                        )

                        break

                if selected:
                    break


            # If no preferred microphone
            # use the first input device

            if selected is None:

                selected = microphones[0]


            self.microphone_index = selected[0]

            print()
            print(
                "Selected microphone:",
                self.microphone_index,
                selected[1]
            )


            self.microphone = sr.Microphone(
                device_index=self.microphone_index
            )

            return True


        except Exception as error:

            print()
            print("Microphone setup error:", error)

            return False


    # ========================================================
    # CALIBRATION
    # ========================================================

    def calibrate(self):

        print()
        print("=" * 50)
        print("MICROPHONE CALIBRATION")
        print("=" * 50)

        if self.microphone is None:

            print("Microphone is not initialized.")

            return False

        try:

            print()
            print(
                "Please remain quiet for a moment..."
            )

            with self.microphone as source:

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

            print(
                "Energy threshold:",
                self.recognizer.energy_threshold
            )

            print("Calibration complete.")

            return True


        except Exception as error:

            print(
                "Calibration warning:",
                error
            )

            # Use a safe default
            self.recognizer.energy_threshold = 300

            return False


    # ========================================================
    # LISTEN
    # ========================================================

    def listen(self, timeout=5, phrase_time_limit=8):

        if self.microphone is None:

            print("Microphone is not ready.")

            return ""


        try:

            print()
            print("Listening...")

            with self.microphone as source:

                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )


            print("Processing...")


            command = self.recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            command = command.strip()

            if command:

                print(
                    "YOU:",
                    command
                )

            return command.lower()


        except sr.WaitTimeoutError:

            print(
                "No speech detected."
            )

            return ""


        except sr.UnknownValueError:

            print(
                "Sorry, I could not understand."
            )

            return ""


        except sr.RequestError as error:

            print(
                "Speech recognition service error:",
                error
            )

            self.speak(
                "I am having trouble connecting to the speech recognition service."
            )

            return ""


        except Exception as error:

            print(
                "Listening error:",
                error
            )

            return ""


    # ========================================================
    # LISTEN UNTIL COMMAND
    # ========================================================

    def listen_until_command(self):

        while True:

            command = self.listen()

            if command:

                return command

            time.sleep(0.2)