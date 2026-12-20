D = [
(51, "Optimizers & Adam", "Optimizers and Adam", "Smarter ways to update weights; Adam is the common default.",
"""Gradient descent-ஓட smart version-கள் இருக்கு. அதுக்கு பேர் Optimizers! Day 51.
SGD: basic version. ஒவ்வொரு batch-க்கும் slope பார்த்து ஒரு அடி.
Momentum: கீழ உருள்ற பந்து மாதிரி. ஒரே திசையில போய்க்கிட்டு இருந்தா speed கூடும். சின்ன குழிகள்ல மாட்டிக்காது.
Adam: ஒவ்வொரு weight-க்கும் தனித்தனி learning rate தானே adjust பண்ணும். Momentum-உம் இருக்கு.
பெரும்பாலான deep learning projects-ல default choice Adam தான். எதை choose பண்றதுன்னு தெரியலன்னா, Adam-ல ஆரம்பிங்க.
நாளைக்கு Day 52: Dropout, Regularization. Follow பண்ணுங்க!"""),
(52, "Dropout", "Dropout and regularization", "Randomly switch off neurons so the network can't just memorise.",
"""Neural network மனப்பாடம் பண்றதை தடுக்க ஒரு trick: Dropout! Day 52.
Training நேரத்துல, ஒவ்வொரு step-லயும் சில neurons-ஐ random-ஆ off பண்ணிடுவோம்.
ஒரு cricket team-ல ஒரே star player-ஐ நம்பியிருந்தா, அவர் out ஆனா team விழுந்துடும். ஒவ்வொரு match-லயும் வேற வேற players-ஐ rest குடுத்தா, எல்லாரும் strong ஆவாங்க.
அதே மாதிரி, network ஒரு சில neurons-ஐ மட்டும் நம்பாம, எல்லாரையும் use பண்ண கத்துக்கும்.
L2 regularization இன்னொரு method: பெரிய weights-க்கு penalty.
நாளைக்கு Day 53: PyTorch vs TensorFlow. Follow பண்ணுங்க!"""),
(53, "PyTorch vs TensorFlow", "PyTorch vs TensorFlow", "The two big deep learning frameworks and which to learn first.",
"""Deep learning-க்கு எந்த framework? PyTorch-ஆ TensorFlow-ஆ? Day 53.
TensorFlow: Google உருவாக்கினது. Keras வச்சு easy-ஆ models build பண்ணலாம். Mobile, production deploy-க்கு நல்ல tools இருக்கு.
PyTorch: Meta உருவாக்கினது. Normal Python code மாதிரியே எழுதலாம். Debug பண்றதும் easy.
இன்னைக்கு research papers பெரும்பாலும் PyTorch-ல தான். Hugging Face models-உம் பெரும்பாலும் PyTorch.
என்னோட suggestion: புதுசா ஆரம்பிக்கிறீங்கன்னா PyTorch கத்துக்கோங்க. Concepts ஒண்ணு தான், அப்புறம் எதுக்கு வேணாலும் மாறலாம்.
நாளைக்கு Day 54: AI-க்கு ஏன் GPU? Follow பண்ணுங்க!"""),
(54, "Why GPUs?", "Why AI needs GPUs", "GPUs do thousands of small math operations in parallel.",
"""Gaming-க்கு உருவாக்கின GPU இன்னைக்கு AI-ஓட இதயம்! ஏன்? Day 54.
CPU-ன்னா சில பெரிய, புத்திசாலி workers. ஒவ்வொரு வேலையையும் வேகமா, ஒண்ணொண்ணா பண்ணுவாங்க.
GPU-ன்னா ஆயிரக்கணக்கான சின்ன workers. ஒவ்வொருத்தரும் simple கணக்கு தான், ஆனா எல்லாரும் ஒரே நேரத்துல.
Neural network-ல கோடிக்கணக்கான simple multiplications இருக்கு. அதுக்கு GPU தான் perfect.
அதனால தான் NVIDIA உலகத்தோட பெரிய companies-ல ஒண்ணா ஆயிடுச்சு.
GPU இல்லையா? Google Colab, Kaggle-ல free GPU கிடைக்கும்.
நாளைக்கு Day 55: CNN. Follow பண்ணுங்க!"""),
(55, "CNN", "Convolutional neural networks", "CNNs are networks built for images.",
"""Face unlock, photo-ல object கண்டுபிடிக்கிறது – இதுக்கு பின்னாடி CNN! Day 55.
CNN-ன்னா Convolutional Neural Network. Images-க்காக design பண்ணின network.
Normal network-க்கு ஒரு photo குடுத்தா, எல்லா pixels-ஐயும் ஒரே நீள list-ஆ பார்க்கும். பக்கத்து pixels-க்கு இடையில இருக்கிற தொடர்பு போயிடும்.
CNN சின்ன சின்ன பகுதிகளா photo-வை scan பண்ணும். முதல் layers edges, corners கண்டுபிடிக்கும். அடுத்த layers shapes. கடைசி layers முழு object.
Medical scans, self-driving cars எல்லாம் CNN use பண்ணுது.
நாளைக்கு Day 56: Convolution filters. Follow பண்ணுங்க!"""),
(56, "Convolution Filters", "Convolution and filters", "A small filter slides over the image to detect patterns.",
"""CNN-க்குள்ள என்ன நடக்குது? Filters! Day 56.
ஒரு சின்ன 3 by 3 numbers table-ஐ filter-ன்னு சொல்லுவோம்.
இந்த filter-ஐ photo மேல இடது பக்கத்துல இருந்து வலது பக்கம், மேல இருந்து கீழ slide பண்ணுவோம். ஒவ்வொரு இடத்துலயும் multiply பண்ணி கூட்டுவோம். இது தான் convolution.
ஒரு filter நேரான lines-ஐ கண்டுபிடிக்கும். இன்னொன்னு குறுக்கு lines. இன்னொன்னு curves.
Instagram filters மாதிரி தான், ஆனா இந்த filters-ஐ நாம design பண்றதில்ல. Training-ல network தானே கத்துக்கும்!
நாளைக்கு Day 57: Pooling. Follow பண்ணுங்க!"""),
(57, "Pooling", "Pooling layers", "Pooling shrinks feature maps while keeping the strongest signals.",
"""Photo-வை சின்னதாக்கியும் முக்கியமானதை விடாம இருக்க: Pooling! Day 57.
Convolution-க்கு அப்புறம் நிறைய data இருக்கும். அதை சுருக்கணும்.
Max pooling: ஒவ்வொரு 2 by 2 கட்டத்துலயும் பெரிய number-ஐ மட்டும் வச்சுக்கும். மீதியை விட்டுடும். Size பாதி ஆயிடும்.
ஒரு class photo-வை zoom out பண்ணாலும் யார் யாருன்னு தெரியும் இல்லையா? அதே idea.
Pooling-னால computation குறையும். Object கொஞ்சம் இடம் மாறியிருந்தாலும் model கண்டுபிடிக்கும்.
Convolution, pooling, convolution, pooling – இப்படி அடுக்கினா ஒரு CNN.
நாளைக்கு Day 58: Image Classification. Follow பண்ணுங்க!"""),
(58, "Image Classification", "Image classification", "Give the model a photo, get back a label.",
"""ஒரு photo குடுத்தா இது என்னன்னு சொல்லணும். Image Classification! Day 58.
Steps இது தான். நிறைய labelled photos சேகரிக்கணும். ஒரே size-க்கு resize பண்ணணும். CNN-ஐ train பண்ணணும். Output-ல softmax probabilities.
2012-ல ImageNet competition-ல AlexNet-ன்னு ஒரு CNN எல்லாரையும் பெரிய வித்தியாசத்துல ஜெயிச்சது. அங்க இருந்து தான் deep learning boom ஆரம்பிச்சது.
இன்னைக்கு plant disease கண்டுபிடிக்கிறது, X-ray-ல problem கண்டுபிடிக்கிறது, factory-ல defective products கண்டுபிடிக்கிறது – எல்லாமே image classification.
நாளைக்கு Day 59: Transfer Learning. Follow பண்ணுங்க!"""),
(59, "Transfer Learning", "Transfer learning", "Start from a model trained on millions of images and adapt it.",
"""Zero-ல இருந்து train பண்ண தேவையில்ல! Transfer Learning. Day 59.
Bike ஓட்ட தெரிஞ்சவங்களுக்கு scooter கத்துக்க ரொம்ப easy. Balance ஏற்கனவே தெரியும்.
அதே மாதிரி, லட்சக்கணக்கான photos-ல train ஆன ResNet மாதிரி model-ஐ எடுப்போம். அது edges, shapes, textures ஏற்கனவே கத்துக்கிச்சு.
கடைசி layer-ஐ மட்டும் மாத்தி, நம்ம சின்ன dataset-ல train பண்ணுவோம். ஒரு சில நூறு photos போதும்!
நேரம் குறையும், GPU செலவு குறையும், accuracy-உம் நல்லா வரும். Real projects-ல இது தான் normal.
நாளைக்கு Day 60: Object Detection, YOLO. Follow பண்ணுங்க!"""),
(60, "Object Detection YOLO", "Object detection with YOLO", "Find every object in a photo and draw a box around it.",
"""Photo-ல என்ன இருக்குன்னு மட்டும் இல்ல, எங்க இருக்குன்னும் சொல்லணும். Object Detection! Day 60.
ஒரு road photo-ல மூணு cars, ரெண்டு bikes, ஒரு person. ஒவ்வொண்ணுக்கும் ஒரு box போட்டு label போடும்.
YOLO-ன்னா You Only Look Once. Photo-வை ஒரே தடவை பார்த்து எல்லா objects-ஐயும் கண்டுபிடிக்கும். அதனால ரொம்ப fast, live video-லயும் work ஆகும்.
CCTV, traffic camera, self-driving car, cricket ball tracking – எல்லா இடத்துலயும் இது தான்.
Ultralytics library வச்சு சில lines-ல try பண்ணலாம்.
Day 60 முடிஞ்சது! நாளைக்கு Day 61: Segmentation. Follow பண்ணுங்க!"""),
]
