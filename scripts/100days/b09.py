D = [
(81, "AI Agents", "What are AI agents?", "An LLM that plans, uses tools and takes actions step by step.",
"""ChatGPT பதில் சொல்லும். AI Agent வேலையே பண்ணும்! Day 81.
Agent-ன்னா ஒரு LLM-க்கு tools குடுக்கிறது. Web search, calculator, code ஓட்டுறது, email அனுப்புறது.
நீங்க ஒரு goal சொல்றீங்க: அடுத்த வார Chennai to Bangalore cheapest train கண்டுபிடி.
Agent யோசிக்கும், ஒரு tool use பண்ணும், result பார்க்கும், அடுத்த step முடிவு பண்ணும். Goal முடியிற வரைக்கும் loop.
Coding agents இப்போ முழு apps-ஐயே build பண்ணுது.
ஆனா முக்கியமான actions-க்கு மனுஷ approval வேணும்.
நாளைக்கு Day 82: Diffusion models. Follow பண்ணுங்க!"""),
(82, "Diffusion Models", "How AI image generators work", "Start from noise and remove it step by step, guided by text.",
"""ஒரு prompt போட்டா AI அழகான photo உருவாக்குது. எப்படி? Day 82: Diffusion.
Training-ல ஒரு photo-வுக்கு கொஞ்சம் கொஞ்சமா noise சேர்ப்பாங்க. கடைசியில TV static மாதிரி வெறும் noise ஆயிடும்.
Model அதோட opposite-ஐ கத்துக்கும்: noise-ல இருந்து கொஞ்சம் கொஞ்சமா noise-ஐ நீக்க.
Generate பண்ணும்போது, random noise-ல ஆரம்பிச்சு, உங்க text prompt-ஐ guide-ஆ வச்சு, step by step clean பண்ணும். கடைசியா ஒரு புது photo!
Stable Diffusion, Midjourney, DALL-E எல்லாம் இந்த idea தான். Video models-உம் அப்படித்தான்.
நாளைக்கு Day 83: GANs. Follow பண்ணுங்க!"""),
(83, "GANs", "Generative adversarial networks", "A generator and a discriminator compete until fakes look real.",
"""ரெண்டு AI-க்கு இடையில போட்டி. அதுல இருந்து fake photos! GAN. Day 83.
GAN-ன்னா Generative Adversarial Network.
Generator: fake photos உருவாக்குற கள்ள நோட்டு அடிக்கிறவன் மாதிரி.
Discriminator: இது real-ஆ fake-ஆன்னு கண்டுபிடிக்கிற police மாதிரி.
ரெண்டும் ஒண்ணோட ஒண்ணு போட்டி போட்டு train ஆகும். Police smart ஆனா, கள்ளன் இன்னும் smart ஆவான். கடைசியில fakes real மாதிரியே இருக்கும்.
இல்லாத மனுஷங்க முகங்களை உருவாக்கின thispersondoesnotexist website GAN தான்.
இன்னைக்கு diffusion அதிகமா use ஆகுது.
நாளைக்கு Day 84: Speech recognition. Follow பண்ணுங்க!"""),
(84, "Speech Recognition", "Speech recognition and Whisper", "Turning spoken audio into text, e.g. with Whisper.",
"""நீங்க பேசுறதை AI எப்படி text-ஆ மாத்துது? Day 84: Speech Recognition.
முதல்ல audio-வை spectrogram-ஆ மாத்துவோம். அது sound-ஓட ஒரு picture மாதிரி. எந்த நேரத்துல எந்த frequency எவ்வளவு சத்தமா இருக்குன்னு காட்டும்.
அப்புறம் ஒரு transformer model அந்த picture-ஐ பார்த்து text எழுதும்.
OpenAI-ஓட Whisper ஒரு famous open model. Tamil உட்பட நூத்துக்கணக்கான மொழிகள் புரியும். Free-ஆ download பண்ணி use பண்ணலாம்.
YouTube auto captions, voice typing, meeting notes – எல்லாமே இது தான்.
நாளைக்கு Day 85: Text to Speech, voice cloning. Follow பண்ணுங்க!"""),
(85, "TTS & Voice Cloning", "Text to speech and voice cloning", "Turning text into natural speech and copying a voice from samples.",
"""இந்த video-ல நீங்க கேட்கிற குரலே AI தான்! Day 85: Text to Speech.
TTS-ன்னா Text to Speech. Text குடுத்தா, மனுஷன் மாதிரி பேசும்.
பழைய TTS robot மாதிரி இருக்கும். இன்னைக்கு deep learning models உணர்ச்சியோட, சரியான இடத்துல pause விட்டு பேசுது.
Voice cloning: ஒருத்தரோட ஒரு நிமிஷ recording குடுத்தா, அவரோட குரல்லயே எதை வேணாலும் பேச வைக்கலாம்.
ஆனா ரொம்ப கவனம். ஒருத்தரோட permission இல்லாம அவங்க குரலை clone பண்றது தப்பு. Scams-க்கு இது use ஆகுது.
நாளைக்கு Day 86: Multimodal AI. Follow பண்ணுங்க!"""),
(86, "Multimodal AI", "Multimodal AI", "Models that understand text, images, audio and video together.",
"""ஒரு photo காட்டி இது என்னன்னு கேட்டா AI சொல்லுது. அது Multimodal! Day 86.
Mode-ன்னா data வகை. Text, image, audio, video.
பழைய models ஒரே ஒரு mode தான். Text model-க்கு photo புரியாது.
Multimodal models எல்லாத்தையும் ஒண்ணா புரிஞ்சுக்கும். ஒரு math problem photo எடுத்து solve பண்ண சொல்லலாம். Fridge photo காட்டி என்ன சமைக்கலாம்னு கேட்கலாம். Live-ஆ camera காட்டி பேசலாம்.
எப்படி? ஒவ்வொரு mode-ஐயும் tokens-ஆ மாத்தி, ஒரே transformer-க்குள்ள அனுப்புறாங்க.
நாளைக்கு Day 87: Reinforcement Learning. Follow பண்ணுங்க!"""),
(87, "Reinforcement Learning", "Reinforcement learning", "An agent learns by trial and error from rewards.",
"""நாய்க்கு trick கத்துக்குடுக்கிற மாதிரி AI-க்கும் கத்துக்குடுக்கலாம்! Day 87.
Reinforcement learning-ல ஒரு agent ஒரு environment-ல இருக்கும். ஒரு action எடுக்கும். நல்லதுன்னா reward, மோசம்னா penalty.
நாய் உட்கார்ந்தா biscuit. இப்படி திரும்ப திரும்ப பண்ணி, அதிக reward வர்ற வழியை கத்துக்கும்.
Data முன்னாடியே தேவையில்ல. Trial and error தான்.
Games, robots நடக்க கத்துக்கிறது, ad bidding, ChatGPT-ஓட RLHF – எல்லாமே இது தான்.
Exploration vs exploitation: புதுசா try பண்றதா, தெரிஞ்ச நல்ல வழியிலயே போறதா – இது தான் பெரிய கேள்வி.
நாளைக்கு Day 88: AlphaGo கதை. Follow பண்ணுங்க!"""),
(88, "Q-Learning & AlphaGo", "Q-learning and AlphaGo", "How RL learned to beat world champions at Go.",
"""2016-ல ஒரு AI உலக Go champion-ஐ தோற்கடிச்சது. Day 88: AlphaGo கதை.
Go chess-ஐ விட ரொம்ப கஷ்டமான game. சாத்தியமான moves universe-ல இருக்கிற atoms-ஐ விட அதிகம்.
Q-learning ஒரு basic RL method. ஒவ்வொரு நிலையிலயும் ஒவ்வொரு move-க்கும் எதிர்காலத்துல எவ்வளவு reward வரும்னு ஒரு score கத்துக்கும்.
AlphaGo deep learning-ஐயும் RL-ஐயும் சேர்த்தது. முதல்ல மனுஷ games பார்த்து கத்துக்கிச்சு. அப்புறம் தன்னோடயே லட்சக்கணக்கான games விளையாடி இன்னும் strong ஆச்சு.
Move 37 மனுஷங்க யோசிக்காத ஒரு move!
நாளைக்கு Day 89: Model Deployment. Follow பண்ணுங்க!"""),
(89, "Model Deployment", "Deploying ML models", "Getting a trained model out of the notebook and into users' hands.",
"""Notebook-ல model work ஆகுது. ஆனா யாரும் use பண்ண முடியல. Deploy பண்ணணும்! Day 89.
Deployment-ன்னா model-ஐ real users use பண்ற மாதிரி வைக்கிறது.
Step ஒண்ணு: train ஆன model-ஐ file-ஆ save பண்ணணும்.
Step ரெண்டு: அதை load பண்ணி, input வாங்கி, prediction குடுக்கிற ஒரு app அல்லது API எழுதணும்.
Step மூணு: cloud-ல ஒரு server-ல ஏத்தணும். Hugging Face Spaces, Vercel, AWS, Google Cloud.
Gradio, Streamlit வச்சு சில நிமிஷத்துல demo app உருவாக்கலாம்.
Deploy பண்ணின project தான் resume-ல அதிக மதிப்பு.
நாளைக்கு Day 90: APIs. Follow பண்ணுங்க!"""),
(90, "APIs & Serving", "APIs and model serving", "An API lets any app send input and get predictions back.",
"""Weather app எப்படி data எடுக்குது? API மூலமா! Day 90.
API-ன்னா ரெண்டு software பேசிக்கிற வழி. Hotel-ல waiter மாதிரி. நீங்க order குடுக்குறீங்க, waiter kitchen-க்கு கொண்டு போய், சாப்பாடு கொண்டு வர்றார். Kitchen-க்குள்ள என்ன நடக்குதுன்னு உங்களுக்கு தெரிய வேண்டாம்.
ML-ல, ஒரு app உங்க model-க்கு input அனுப்பும், model prediction-ஐ JSON-ஆ திருப்பி அனுப்பும்.
Python-ல FastAPI வச்சு easy-ஆ ஒரு model API எழுதலாம்.
OpenAI, Claude API-களும் இப்படித்தான். உங்க app-ல AI சேர்க்க ஒரு API call போதும்.
Day 90 முடிஞ்சது! நாளைக்கு Day 91: MLOps. Follow பண்ணுங்க!"""),
]
