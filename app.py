import sounddevice as sd
import soundfile as sf
import whisper
from openai import OpenAI
from gtts import gTTS

language = "pt"
SAMPLE_RATE = 44100

#função pra gravar o audio do microfone por 5 segs
def record(sec=5):
    audio = sd.rec(int(sec * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    file_name = "request_audio.wav"
    sf.write(file_name, audio, SAMPLE_RATE)
    return file_name

print("ouvindo \n")
record_file = record()


#Transcrição do audio pra texto gravado pelo usuário
model = whisper.load_model("small")
result = model.transcribe(record_file, fp16=False, language=language)
transcription = result["text"]
print(transcription)


#Integração do chatgpt no projeto
client = OpenAI(api_key="SUA API KEY")
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[ { "role": "user", "content": transcription } ]
)

chatgpt_response = response.choices[0].message.content
print(chatgpt_response)


#Resposta do chatgpt por voz
gtts_object = gTTS(text=chatgpt_response, lang=language, slow=False)
response_audio = "response_audio.mp3"
gtts_object.save(response_audio)
data, samplerate = sf.read(response_audio)
sd.play(data, samplerate)
sd.wait()