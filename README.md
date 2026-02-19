
Assistente de voz que grava o que você fala, transcreve com Whisper, consulta o ChatGPT e responde em voz.

!Baseado no projeto apresentado pelo Especialista Venilton Falvo Jr no módulo <strong>Os Pilares Formais da IA: do Machine Learning á IA Generativa<strong>!

## Como funciona

1. Grava o áudio do microfone por 5 segundos
2. Transcreve com Whisper
3. Envia a transcrição ao ChatGPT
4. Responde em voz com gTTS

## Requisitos

- Python 3.x
- FFmpeg instalado no sistema
- Conta na [OpenAI](https://platform.openai.com) com créditos

## Instalação

```bash
pip install sounddevice soundfile openai-whisper openai gtts
```

## Configuração

No arquivo `app.py`, substitua a chave da OpenAI:

```python
client = OpenAI(api_key="SUA_CHAVE_AQUI")
```

## Uso

```bash
python app.py
```
