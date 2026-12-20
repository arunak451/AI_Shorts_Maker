D = [
(71, "BERT vs GPT", "BERT vs GPT", "BERT reads text to understand it; GPT writes text one token at a time.",
"""ரெண்டும் transformers தான். ஆனா வேலை வேற! Day 71: BERT vs GPT.
BERT: Google உருவாக்கினது. ஒரு வாக்கியத்தை இடது, வலது ரெண்டு பக்கமும் ஒரே நேரத்துல படிக்கும். Training-ல சில வார்த்தைகளை மறைச்சு, அது என்னன்னு guess பண்ண கத்துக்கும். புரிஞ்சுக்கிறதுல expert. Google search இதை use பண்ணுது.
GPT: OpenAI உருவாக்கினது. இடது பக்கத்துல இருந்து மட்டும் படிச்சு, அடுத்த வார்த்தையை guess பண்ணும். எழுதுறதுல expert.
Simple-ஆ: BERT ஒரு நல்ல reader, GPT ஒரு நல்ல writer.
நாளைக்கு Day 72: LLM-ன்னா என்ன? Follow பண்ணுங்க!"""),
(72, "What is an LLM?", "What is a large language model?", "A huge transformer trained to predict the next token on internet-scale text.",
"""ChatGPT, Claude, Gemini – எல்லாமே LLM. அப்படின்னா என்ன? Day 72.
LLM-ன்னா Large Language Model.
Large: கோடிக்கணக்கான, சில நேரம் லட்சம் கோடி parameters. Internet-ல இருக்கிற books, websites, code எல்லாத்துலயும் train ஆனது.
அதோட வேலை ரொம்ப simple: அடுத்த token என்னன்னு guess பண்றது. அவ்வளவு தான்.
ஆனா இவ்வளவு பெரிய scale-ல அதை பண்ணும்போது, grammar, facts, reasoning, coding எல்லாம் அதுவே கத்துக்குது.
Autocomplete-ஓட super powerful version-ன்னு நினைச்சுக்கோங்க.
நாளைக்கு Day 73: ChatGPT எப்படி train ஆச்சு? Follow பண்ணுங்க!"""),
(73, "How ChatGPT is trained", "How ChatGPT is trained", "Pretraining, then instruction tuning, then RLHF.",
"""ChatGPT ஒரே நாள்ல உருவாகல. மூணு stages! Day 73.
Stage ஒண்ணு: Pretraining. Internet text-ல அடுத்த வார்த்தையை guess பண்ண கத்துக்குது. இப்போ அதுக்கு நிறைய தெரியும், ஆனா பேச தெரியாது.
Stage ரெண்டு: Instruction tuning. மனுஷங்க எழுதின கேள்வி-பதில் examples-ல train பண்றாங்க. இப்போ கேள்விக்கு பதில் சொல்ல கத்துக்குது.
Stage மூணு: RLHF. Reinforcement Learning from Human Feedback. Model-ஓட ரெண்டு பதில்கள்ல எது நல்லதுன்னு மனுஷங்க rank பண்றாங்க. அதை வச்சு model இன்னும் helpful-ஆ, safe-ஆ மாறுது.
நாளைக்கு Day 74: Context window. Follow பண்ணுங்க!"""),
(74, "Context Window", "Tokens and context window", "The context window is how much text a model can see at once.",
"""ChatGPT ரொம்ப நீளமான chat-ல ஆரம்பத்துல சொன்னதை மறக்குது. ஏன்? Day 74.
ஒவ்வொரு LLM-க்கும் ஒரு context window இருக்கு. ஒரே நேரத்துல எத்தனை tokens பார்க்க முடியும்ங்கிற limit.
உங்க கேள்வி, முந்தின messages, upload பண்ண documents, model-ஓட பதில் – எல்லாமே அந்த window-க்குள்ள அடங்கணும்.
Window பெருசா இருந்தா முழு book-ஐயும் ஒரே நேரத்துல படிக்க முடியும். இன்னைக்கு சில models லட்சக்கணக்கான tokens handle பண்ணும்.
API-ல tokens வச்சு தான் காசு கணக்கு போடுவாங்க.
நாளைக்கு Day 75: Prompt Engineering. Follow பண்ணுங்க!"""),
(75, "Prompt Engineering", "Prompt engineering", "Clear role, context, examples and format get much better answers.",
"""ஒரே AI, ஆனா கேட்கிற விதத்துல answer மாறும்! Prompt Engineering. Day 75.
Tip ஒண்ணு: context குடுங்க. நான் ஒரு college student, beginner-க்கு புரியிற மாதிரி சொல்லுன்னு சொல்லுங்க.
Tip ரெண்டு: தெளிவா கேளுங்க. எதை, எவ்வளவு நீளத்துல, எந்த format-ல வேணும்.
Tip மூணு: examples குடுங்க. இப்படி ஒரு output வேணும்னு ஒரு sample காட்டுங்க.
Tip நாலு: கஷ்டமான கேள்விக்கு step by step யோசிக்க சொல்லுங்க.
Vague-ஆ கேட்டா vague answer. Specific-ஆ கேட்டா specific answer.
நாளைக்கு Day 76: Hallucination. Follow பண்ணுங்க!"""),
(76, "Hallucination", "AI hallucination", "LLMs can state false things confidently; always verify.",
"""AI தைரியமா பொய் சொல்லும்! அதுக்கு பேர் Hallucination. Day 76.
LLM-க்கு உண்மை எது, பொய் எதுன்னு தெரியாது. நம்பகமா தெரியுற அடுத்த வார்த்தையை தான் எழுதுது.
அதனால இல்லாத book, இல்லாத court case, தப்பான phone number எல்லாம் ரொம்ப confident-ஆ சொல்லிடும்.
எப்படி தவிர்க்கிறது? Source கேளுங்க, அதை நீங்களே check பண்ணுங்க. Documents குடுத்து அதுல இருந்து மட்டும் பதில் சொல்ல சொல்லுங்க. தெரியலன்னா தெரியலன்னு சொல்லு-ன்னு prompt-ல சொல்லுங்க.
Medical, legal, money விஷயங்கள்ல கண்டிப்பா verify பண்ணணும்.
நாளைக்கு Day 77: RAG. Follow பண்ணுங்க!"""),
(77, "RAG", "Retrieval-augmented generation", "Fetch relevant documents first, then let the LLM answer from them.",
"""ChatGPT-க்கு உங்க company documents தெரியாது. ஆனா RAG வச்சா தெரியும்! Day 77.
RAG-ன்னா Retrieval Augmented Generation.
Step ஒண்ணு: உங்க documents-ஐ சின்ன துண்டுகளா வெட்டி, ஒவ்வொண்ணையும் embedding-ஆ மாத்தி store பண்ணுவோம்.
Step ரெண்டு: user கேள்வி கேட்டா, அந்த கேள்விக்கு பொருத்தமான துண்டுகளை தேடி எடுப்போம்.
Step மூணு: அந்த துண்டுகளையும் கேள்வியையும் சேர்த்து LLM-க்கு குடுப்போம். இதை வச்சு பதில் சொல்லுன்னு.
Open book exam மாதிரி. Hallucination குறையும், புது data-வும் use பண்ணலாம்.
நாளைக்கு Day 78: Vector Databases. Follow பண்ணுங்க!"""),
(78, "Vector Databases", "Vector databases", "Databases that search by meaning using embeddings.",
"""Keyword இல்லாமலே அர்த்தத்தை வச்சு தேடலாம்! Vector Database. Day 78.
Normal database-ல fees-ன்னு தேடினா, fees-ங்கிற வார்த்தை இருக்கிற rows மட்டும் வரும்.
Vector database-ல text-ஐ embeddings-ஆ store பண்ணுவோம். College-க்கு எவ்வளவு கட்டணும்-ன்னு கேட்டா கூட, fees பத்தின document-ஐ கண்டுபிடிக்கும். ஏன்னா அர்த்தம் பக்கத்துல இருக்கு.
லட்சக்கணக்கான vectors-ல ஒரு நொடிக்குள்ள பக்கத்துல இருக்கிறதை தேடும்.
Pinecone, Chroma, Qdrant, pgvector popular options. RAG-க்கு இது தான் backbone.
நாளைக்கு Day 79: Fine-tuning vs Prompting. Follow பண்ணுங்க!"""),
(79, "Fine-tuning vs Prompting", "Fine-tuning vs prompting", "Try prompting and RAG first; fine-tune for style or narrow tasks.",
"""AI-ஐ உங்க வேலைக்கு ஏத்த மாதிரி மாத்த மூணு வழி. எதை choose பண்றது? Day 79.
Prompting: instructions, examples குடுக்கிறது. Free, fast. எப்பவுமே இதுல ஆரம்பிங்க.
RAG: புது தகவல்கள், உங்க documents தேவைன்னா.
Fine-tuning: உங்க examples-ல model-ஐ இன்னும் கொஞ்சம் train பண்றது. ஒரு குறிப்பிட்ட style, format, அல்லது narrow task-ஐ ரொம்ப நல்லா பண்ணணும்னா.
Rule of thumb: knowledge வேணும்னா RAG. Behaviour மாறணும்னா fine-tuning.
Fine-tuning-க்கு நல்ல data, GPU, நேரம் தேவை.
நாளைக்கு Day 80: LoRA. Follow பண்ணுங்க!"""),
(80, "LoRA", "LoRA fine-tuning", "Train tiny add-on weights instead of the whole model.",
"""Billion parameters model-ஐ ஒரு சாதாரண GPU-ல fine-tune பண்ண முடியுமா? LoRA வச்சு முடியும்! Day 80.
LoRA-ன்னா Low-Rank Adaptation.
முழு model-ஐயும் train பண்ணாம, original weights-ஐ freeze பண்ணிடுவோம். பக்கத்துல ரொம்ப சின்ன extra weights சேர்த்து, அதை மட்டும் train பண்ணுவோம்.
ஒரு பெரிய book-ஐ திருப்பி எழுதாம, sticky notes ஒட்டுற மாதிரி.
Memory, நேரம், காசு எல்லாம் பல மடங்கு குறையும். ஒரு base model-க்கு பல LoRA adapters வச்சுக்கலாம்.
Stable Diffusion art styles பெரும்பாலும் LoRA தான்.
Day 80 முடிஞ்சது! நாளைக்கு Day 81: AI Agents. Follow பண்ணுங்க!"""),
]
