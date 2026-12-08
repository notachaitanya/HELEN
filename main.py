import ctypes
import time
from SOUND import listen
from SOUND import speak
from BRAIN import Choise 
from BRAIN.ollama import ollamaSend


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

EVENT_START = "Global\\HelenListenStart"
EVENT_STOP = "Global\\HelenListenStop"
MUTEX_NAME = "Global\\helenProcess"

motherVariable = True

mutex = None
start_event = None
stop_event = None


def create_mutex():

    handle = kernel32.CreateMutexW(
        None,
        True,
        MUTEX_NAME
    )

    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())

    if ctypes.get_last_error() == 183:
        kernel32.CloseHandle(handle)
        raise RuntimeError("Helen is already running.")

    return handle


def create_event(name, manual_reset):

    handle = kernel32.CreateEventW(
        None,
        manual_reset,
        False,
        name
    )

    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())

    if ctypes.get_last_error() == 183:
        kernel32.CloseHandle(handle)
        raise RuntimeError(f"Event already exists: {name}")

    return handle


try:

    mutex = create_mutex()

    start_event = create_event(EVENT_START, False)
    stop_event = create_event(EVENT_STOP, True)

    speak.initialize_audio()

    print("Helen ready. Hold X1 to talk.")

    while motherVariable:

        # print("\nHelen sleeping. Waiting for X1...")

        kernel32.WaitForSingleObject(start_event, 0xFFFFFFFF)

        kernel32.ResetEvent(stop_event)

        print("HELEN ACTIVATED!")

        query = listen.listen(stop_event)

        print("LISTEN RETURNED:", repr(query))

        if not isinstance(query, str) or not query.strip():
            continue

        print("RECOGNIZED SPEECH:", query)

        if "helen exit" in query.lower():
            speak.speak("Shutting down. Goodbye.")
            motherVariable = False
            break

        if "go to sleep" in query.lower():
            speak.speak("Going to sleep. Call me when you need me.")
            continue

        print("SENDING QUERY TO CHOICE...")

        answer = Choise.choise(query)
# query="users ask was : helen i tell em about our last project and where we left it off ,which tool should you call? memory,internet,spotify"
# answer = ollamaSend.send(query)

        print("CHOICE RETURNED:", repr(answer))

        if answer:
            speak.speak(str(answer))

finally:

    speak.shutdown()

    if start_event:
        kernel32.CloseHandle(start_event)

    if stop_event:
        kernel32.CloseHandle(stop_event)

    if mutex:
        kernel32.ReleaseMutex(mutex)
        kernel32.CloseHandle(mutex)
