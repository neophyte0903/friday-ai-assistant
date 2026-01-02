import streamlit as st

from core.stt import record_audio,speech_to_text
from core.tts import speak
from core.llm import ask_ollama

#page config-----
st.set_page_config(
    page_title="Friday AI Assistant",
    page_icon=":robot_face:",
    layout="centered",
)

#-----UI-----
st.title("🎙️ Offline Voice Assistant")
st.caption("Runs fully locally using Ollama (no internet, no APIs)")

st.divider()

#---state---

if "transcript" not in st.session_state:
    st.session_state["transcript"] = ""

if "response" not in st.session_state:
    st.session_state["response"] = ""



#-----controls----
col1, col2 = st.columns(2)

with col1:
    speak_btn = st.button("🎤 Speak")

with col2:
    test_btn = st.button("📝 Test with text")


#speaker test
if test_btn:
    speak("speakers are working fine")
    
#-----main flow----
if speak_btn:
    with st.spinner("listening..."):
        audio_file = record_audio(duration=5)
        transcript= speech_to_text(audio_file)
        st.session_state["transcript"] = transcript


    if transcript.strip()=='':
        st.warning("No speech detected. Please try again.")
    else:
        with st.spinner("thinking..."):
            response = ask_ollama(st.session_state["transcript"])
            st.session_state["response"] = response
            speak(response)

#---ooutput---
if st.session_state["transcript"]:
    st.subheader("🧑 You said")
    st.write(st.session_state["transcript"])

if st.session_state["response"]:
    st.subheader("🤖 Assistant")
    st.write(st.session_state["response"])

st.divider()
st.caption("Status: 🟢 Ollama running locally on localhost:11434")
