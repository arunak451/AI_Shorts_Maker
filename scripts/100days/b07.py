D = [
(61, "Image Segmentation", "Image segmentation", "Label every pixel, not just a box.",
"""Box போதாது, ஒவ்வொரு pixel-உம் என்னன்னு சொல்லணும்! Segmentation. Day 61.
Object detection ஒரு செவ்வக box போடும். Segmentation object-ஓட சரியான shape-ஐ வெட்டி எடுக்கும்.
Zoom call-ல background blur ஆகுது இல்லையா? உங்க உடம்போட pixels எது, background எது-ன்னு model பிரிக்குது. அது தான் segmentation.
Medical-ல tumor எவ்வளவு பெருசுன்னு அளக்கலாம். Self-driving car-ல road எது, footpath எது-ன்னு பிரிக்கலாம்.
U-Net ஒரு popular model. Meta-வோட SAM ஒரு click-ல எதையும் segment பண்ணும்.
நாளைக்கு Day 62: Face Recognition. Follow பண்ணுங்க!"""),
(62, "Face Recognition", "How face recognition works", "Turn a face into a vector and compare vectors.",
"""உங்க phone உங்க முகத்தை எப்படி அடையாளம் கண்டுபிடிக்குது? Day 62.
Step ஒண்ணு: face detection. Photo-ல முகம் எங்க இருக்குன்னு கண்டுபிடிக்கும்.
Step ரெண்டு: முகத்தை ஒரு vector-ஆ மாத்தும். 128 அல்லது 512 numbers. இதுக்கு face embedding-ன்னு பேர்.
Step மூணு: setup பண்ணும்போது save பண்ணின vector-ஓட compare பண்ணும். ரொம்ப பக்கத்துல இருந்தா, அது நீங்க தான். Unlock!
Glasses போட்டாலும், தாடி வளர்ந்தாலும் work ஆகும்.
ஆனா privacy ரொம்ப முக்கியம். Permission இல்லாம யாரோட முகத்தையும் use பண்ணக்கூடாது.
நாளைக்கு Day 63: Data Augmentation. Follow பண்ணுங்க!"""),
(63, "Data Augmentation", "Data augmentation", "Create more training data by flipping, rotating and tweaking images.",
"""Data கம்மியா இருக்கா? புதுசா உருவாக்கலாம்! Data Augmentation. Day 63.
ஒரு பூனை photo-வை flip பண்ணா, அது இன்னும் பூனை தான். கொஞ்சம் rotate பண்ணாலும், zoom பண்ணாலும், brightness மாத்தினாலும் பூனை தான்.
இப்படி ஒரு photo-ல இருந்து பத்து வித்தியாசமான photos உருவாக்கலாம். Model-க்கு அதிக examples கிடைக்கும்.
Bonus: model overfitting ஆகாது. பூனை எந்த angle-ல இருந்தாலும் கண்டுபிடிக்க கத்துக்கும்.
Audio-க்கு noise சேர்க்கலாம், text-க்கு synonyms மாத்தலாம்.
ஆனா கவனம்: number 6-ஐ தலைகீழா திருப்பினா 9 ஆயிடும்!
நாளைக்கு Day 64: RNN. Follow பண்ணுங்க!"""),
(64, "RNN", "Recurrent neural networks", "Networks with memory for sequences like text and audio.",
"""வாக்கியத்தை புரிஞ்சுக்க முந்தின வார்த்தைகள் ஞாபகம் இருக்கணும். அதுக்கு RNN! Day 64.
RNN-ன்னா Recurrent Neural Network.
சாதாரண network ஒவ்வொரு input-ஐயும் தனியா பார்க்கும். RNN ஒரு வார்த்தையை படிச்சு, அதோட சுருக்கத்தை memory-ல வச்சுக்கிட்டு, அடுத்த வார்த்தைக்கு போகும்.
நான் Chennai-ல பொறந்தேன், அதனால எனக்கு நல்லா பேச தெரியும்... அடுத்த வார்த்தை Tamil-ன்னு guess பண்ண Chennai ஞாபகம் இருக்கணும்.
Problem: நீளமான வாக்கியங்கள்ல ஆரம்பத்துல இருந்ததை மறந்துடும்.
நாளைக்கு Day 65: LSTM. Follow பண்ணுங்க!"""),
(65, "LSTM", "LSTM networks", "An RNN with gates that decide what to remember and forget.",
"""RNN-க்கு மறதி அதிகம். அதுக்கு தீர்வு LSTM! Day 65.
LSTM-ன்னா Long Short-Term Memory.
இதுக்குள்ள மூணு gates இருக்கு. Forget gate: எதை மறக்கலாம்னு முடிவு பண்ணும். Input gate: புதுசா எதை ஞாபகம் வச்சுக்கணும். Output gate: இப்போ எதை வெளிய சொல்லணும்.
ஒரு நல்ல student notes எடுக்கிற மாதிரி. முக்கியமானதை highlight பண்ணி, தேவையில்லாததை அடிச்சுடுவாங்க.
Transformers வர்றதுக்கு முன்னாடி Google Translate, speech recognition எல்லாம் LSTM தான்.
நாளைக்கு Day 66: NLP அறிமுகம். Follow பண்ணுங்க!"""),
(66, "What is NLP?", "Introduction to NLP", "NLP teaches computers to understand and generate human language.",
"""Computer-க்கு நம்ம மொழி புரியணும். அது தான் NLP! Day 66.
NLP-ன்னா Natural Language Processing. மனுஷங்க பேசுற, எழுதுற மொழியை computer புரிஞ்சுக்கவும், உருவாக்கவும் வைக்கிறது.
எங்க எல்லாம் இருக்கு? Google Translate, WhatsApp-ல next word suggestion, Alexa, spam filter, customer care chatbots, ChatGPT.
மொழி ரொம்ப கஷ்டம். ஒரே வார்த்தைக்கு பல அர்த்தம். Sarcasm இருக்கு. Tanglish மாதிரி கலந்து பேசுறோம்.
இந்த சவால்களை தான் NLP solve பண்ணுது.
நாளைக்கு Day 67: Tokenization. Follow பண்ணுங்க!"""),
(67, "Tokenization", "Tokenization", "Split text into small pieces called tokens before the model reads it.",
"""ChatGPT உங்க வார்த்தைகளை அப்படியே படிக்கிறதில்ல. Tokens-ஆ உடைக்குது! Day 67.
Tokenization-ன்னா text-ஐ சின்ன துண்டுகளா உடைக்கிறது.
ஒரு token ஒரு முழு வார்த்தையா இருக்கலாம், அல்லது வார்த்தையோட ஒரு பகுதியா இருக்கலாம். Unhappiness-ஐ un, happi, ness-ன்னு உடைக்கலாம்.
ஒவ்வொரு token-க்கும் ஒரு ID number. Model அந்த numbers-ஐ தான் பார்க்கும்.
ஒரு சுவாரஸ்யமான விஷயம்: English-ஐ விட Tamil-க்கு அதிக tokens ஆகும். அதனால Tamil-ல பேசினா API செலவும் அதிகம்.
நாளைக்கு Day 68: Word Embeddings. Follow பண்ணுங்க!"""),
(68, "Word Embeddings", "Word embeddings", "Words become vectors; similar meanings land close together.",
"""King மைனஸ் Man ப்ளஸ் Woman சமம் Queen! இது எப்படி? Day 68.
Word embedding-ன்னா ஒவ்வொரு வார்த்தையையும் ஒரு vector-ஆ, அதாவது numbers list-ஆ மாத்துறது.
அர்த்தம் similar-ஆ இருக்கிற வார்த்தைகள் பக்கத்து பக்கத்துல இருக்கும். Dog, puppy பக்கத்துல. Dog, car தூரத்துல.
இன்னும் magic: vectors-ல கணக்கு போட முடியும். King vector-ல இருந்து man-ஐ கழிச்சு woman-ஐ கூட்டினா, Queen vector பக்கத்துல வரும்!
Word2Vec இந்த idea-வை famous ஆக்கிச்சு. இன்னைக்கு LLMs-ஓட முதல் step-உம் embeddings தான்.
நாளைக்கு Day 69: Attention. Follow பண்ணுங்க!"""),
(69, "Attention", "The attention mechanism", "Each word looks at the other words that matter most to it.",
"""ChatGPT-ஓட ரகசியம் ஒரே வார்த்தை: Attention! Day 69.
அவன் bank-க்கு போனான், ஆனா அது மூடியிருந்துச்சு. இங்க அது-ன்னா என்ன? Bank தான்னு நமக்கு உடனே தெரியும்.
Attention mechanism model-க்கு இதை பண்ண கத்துக்குடுக்குது. ஒவ்வொரு வார்த்தையும், வாக்கியத்துல இருக்கிற மத்த எல்லா வார்த்தைகளையும் பார்த்து, யாருக்கு அதிக கவனம் குடுக்கணும்னு score போடும்.
RNN மாதிரி ஒண்ணொண்ணா படிக்க வேண்டாம். எல்லா வார்த்தைகளையும் ஒரே நேரத்துல பார்க்கலாம். நீளமான text-லயும் மறக்காது.
நாளைக்கு Day 70: Transformer. Follow பண்ணுங்க!"""),
(70, "Transformers", "The Transformer architecture", "The 2017 architecture behind ChatGPT, built on attention.",
"""ChatGPT-ல இருக்கிற T-ன்னா என்ன தெரியுமா? Transformer! Day 70.
2017-ல Google researchers Attention Is All You Need-ன்னு ஒரு paper வெளியிட்டாங்க. அது தான் Transformer.
RNN, LSTM எல்லாத்தையும் தூக்கி போட்டு, attention மட்டும் வச்சு ஒரு architecture.
எல்லா வார்த்தைகளையும் ஒரே நேரத்துல process பண்ண முடியும். அதனால GPU-ல ரொம்ப fast-ஆ train பண்ணலாம். பெரிய data, பெரிய models சாத்தியம் ஆச்சு.
GPT, Claude, Gemini, BERT, image models கூட இன்னைக்கு transformers தான்.
Day 70 முடிஞ்சது! நாளைக்கு Day 71: BERT vs GPT. Follow பண்ணுங்க!"""),
]
