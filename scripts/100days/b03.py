D = [
(21, "KNN", "K-Nearest Neighbors", "Classify a new point by looking at its closest neighbours.",
"""உன் friends யாருன்னு சொல்லு, நீ யாருன்னு சொல்றேன். இது தான் KNN! Day 21.
KNN-ன்னா K Nearest Neighbors.
ஒரு புது fruit வந்திருக்கு. அதோட size, color பார்த்து, data-ல அதுக்கு ரொம்ப பக்கத்துல இருக்கிற ஐந்து fruits-ஐ எடுப்போம். அதுல நாலு mango-ன்னா, இதுவும் mango தான்.
இங்க K-ன்னா எத்தனை neighbors பார்க்கணும்னு சொல்ற number.
Training-னே இல்ல. Data-வை ஞாபகம் வச்சுக்கிட்டு, தேவைப்படும்போது compare பண்ணும். அதனால பெரிய data-ல slow ஆகும்.
நாளைக்கு Day 22: Decision Tree. Follow பண்ணுங்க!"""),
(22, "Decision Tree", "Decision trees", "A tree of yes/no questions that leads to an answer.",
"""ஒரு game ஞாபகம் இருக்கா? Yes or no கேள்வி கேட்டு answer கண்டுபிடிக்கிறது. அது தான் Decision Tree! Day 22.
Loan குடுக்கலாமா? சம்பளம் முப்பதாயிரத்துக்கு மேலயா? ஆமா. பழைய loan நிலுவை இருக்கா? இல்ல. அப்போ loan approve.
Model data-வை பார்த்து, எந்த கேள்வி முதல்ல கேட்டா data நல்லா பிரியும்னு தானே கண்டுபிடிக்கும்.
பெரிய plus: எப்படி முடிவு எடுத்துச்சுன்னு மனுஷனுக்கு தெளிவா புரியும்.
Minus: tree ரொம்ப ஆழமா போனா, training data-வை மனப்பாடம் பண்ணிடும்.
நாளைக்கு Day 23: Random Forest. Follow பண்ணுங்க!"""),
(23, "Random Forest", "Random forest", "Many decision trees vote together for a stronger answer.",
"""ஒரு மரம் தப்பு பண்ணலாம். நூறு மரம் சேர்ந்தா? Random Forest! Day 23.
ஒரு doctor-கிட்ட கேட்கிறதை விட, பத்து doctors-கிட்ட கேட்டு majority சொல்றதை நம்பலாம் இல்லையா?
Random Forest நிறைய decision trees-ஐ உருவாக்கும். ஒவ்வொரு tree-க்கும் data-வோட ஒரு random பகுதி, சில random features மட்டும் குடுக்கும்.
அப்புறம் எல்லா trees-உம் vote போடும். Majority தான் final answer.
தனி tree-யை விட accurate, overfitting-உம் குறைவு. Table data-க்கு இது ரொம்ப strong-ஆன default choice.
நாளைக்கு Day 24: SVM. Follow பண்ணுங்க!"""),
(24, "SVM", "Support Vector Machine", "SVM draws the widest possible boundary between two classes.",
"""ரெண்டு groups-ஐ பிரிக்கிற best line எது? SVM சொல்லும்! Day 24.
SVM-ன்னா Support Vector Machine.
ஒரு ரோட்டுல ரெண்டு பக்கமும் வீடுகள் இருக்கு. நடுவுல ரோடு எவ்வளவு அகலமா போட முடியுமோ அவ்வளவு அகலமா போடணும். அது தான் SVM-ஓட idea.
Boundary-க்கு ரொம்ப பக்கத்துல இருக்கிற points-க்கு support vectors-ன்னு பேர். அவங்க தான் boundary-ஐ முடிவு பண்றாங்க.
Straight line போதலைன்னா, kernel trick use பண்ணி curve boundary கூட போடலாம்.
Deep learning-க்கு முன்னாடி இது தான் super star.
நாளைக்கு Day 25: Naive Bayes. Follow பண்ணுங்க!"""),
(25, "Naive Bayes", "Naive Bayes", "A fast probability-based classifier, classic for spam filtering.",
"""உங்க spam folder-ஓட பழைய hero: Naive Bayes! Day 25.
ஒரு mail-ல free, offer, lottery மாதிரி words இருந்தா, அது spam-ஆ இருக்க chance அதிகம்.
Naive Bayes ஒவ்வொரு word-உம் spam mails-ல எவ்வளவு அடிக்கடி வருது, normal mails-ல எவ்வளவு வருதுன்னு கணக்கு போடும். அப்புறம் probabilities-ஐ சேர்த்து முடிவு சொல்லும்.
Naive-ன்னு ஏன் பேர்? ஒவ்வொரு word-உம் தனித்தனி-ன்னு அப்பாவியா நம்புது. உண்மையில அப்படி இல்ல. ஆனாலும் நல்லா work ஆகுது!
ரொம்ப fast, கம்மி data போதும்.
நாளைக்கு Day 26: K-Means clustering. Follow பண்ணுங்க!"""),
(26, "K-Means Clustering", "K-means clustering", "Group similar items without any labels.",
"""Label இல்லாத data-வை groups-ஆ பிரிக்கணுமா? K-Means! Day 26.
ஒரு supermarket-ல ஆயிரம் customers இருக்காங்க. யாரு எப்படி வாங்குறாங்கன்னு groups-ஆ பிரிக்கணும்.
K-Means-ல முதல்ல எத்தனை groups வேணும்னு சொல்லணும். அது தான் K.
Model random-ஆ K center points வைக்கும். ஒவ்வொரு customer-உம் பக்கத்துல இருக்கிற center-ஓட சேரும். அப்புறம் center-ஐ group-ஓட நடுவுக்கு நகர்த்தும். மாற்றம் நிக்கிற வரைக்கும் repeat.
இப்படி பெரிய செலவு பண்றவங்க, offer-க்கு மட்டும் வர்றவங்க மாதிரி groups கிடைக்கும்.
நாளைக்கு Day 27: PCA. Follow பண்ணுங்க!"""),
(27, "PCA", "PCA dimensionality reduction", "PCA squeezes many features into a few that keep most information.",
"""நூறு columns data-வை ரெண்டு columns-ஆ சுருக்க முடியுமா? PCA! Day 27.
ஒரு 3D object-ஓட நிழல் சுவர்ல 2D-ஆ விழும். சரியான angle-ல light அடிச்சா, அந்த நிழல் பார்த்தே object என்னன்னு புரியும்.
PCA அதே தான் பண்ணுது. Data அதிகமா மாறுற திசைகளை கண்டுபிடிச்சு, அந்த திசைகள்ல மட்டும் data-வை வைக்கும்.
அதிகமான features-ஐ கம்மியா ஆக்கலாம். Training fast ஆகும், graph-ல plot பண்ணவும் முடியும்.
ஆனா புது features-க்கு நேரடி அர்த்தம் இருக்காது.
நாளைக்கு Day 28: Overfitting. Follow பண்ணுங்க!"""),
(28, "Overfitting", "Overfitting", "The model memorises training data and fails on new data.",
"""Training-ல 100 மார்க், test-ல fail! இது தான் Overfitting. Day 28.
ஒரு student கேள்வி-பதில் எல்லாத்தையும் மனப்பாடம் பண்ணிட்டான். அதே கேள்வி வந்தா full மார்க். கொஞ்சம் மாத்தி கேட்டா ஒண்ணும் தெரியாது.
Model-உம் அப்படித்தான். Training data-ல இருக்கிற noise-ஐ கூட கத்துக்கிட்டா, புது data-ல மோசமா பண்ணும்.
எப்படி கண்டுபிடிக்கிறது? Training accuracy ரொம்ப அதிகம், test accuracy ரொம்ப கம்மி.
Fix: இன்னும் அதிக data, simple model, regularization, dropout.
நாளைக்கு Day 29: Underfitting, bias-variance. Follow பண்ணுங்க!"""),
(29, "Underfitting & Bias", "Underfitting and bias-variance", "Too simple a model misses patterns; balance simplicity and flexibility.",
"""Overfitting-க்கு opposite: Underfitting! Day 29.
இங்க student சரியா படிக்கவே இல்ல. Training-லயும் fail, test-லயும் fail.
Model ரொம்ப simple-ஆ இருந்தா இப்படி ஆகும். Curve-ஆ இருக்கிற data-க்கு straight line போட்ட மாதிரி.
இதை bias-ன்னு சொல்லுவோம். Overfitting-ஐ variance-ன்னு சொல்லுவோம்.
Model ரொம்ப simple: high bias. ரொம்ப complex: high variance. நடுவுல சரியான balance கண்டுபிடிக்கிறது தான் ML engineer-ஓட வேலை.
இதுக்கு பேர் bias-variance tradeoff.
நாளைக்கு Day 30: Cross-validation. Follow பண்ணுங்க!"""),
(30, "Cross-Validation", "Cross-validation", "Test the model on several different splits for a fair score.",
"""ஒரே ஒரு test-ல நல்லா பண்ணா போதுமா? இல்ல! Day 30: Cross-validation.
சில நேரம் test data தற்செயலா easy-ஆ அமைஞ்சுடும். அப்போ model நல்லா இருக்கிற மாதிரி பொய்யா தெரியும்.
K-fold cross-validation-ல data-வை ஐந்து பங்கா பிரிப்போம். ஒவ்வொரு முறையும் ஒரு பங்கை test-க்கு வச்சு, மீதி நாலுல train பண்ணுவோம். ஐந்து முறை.
ஐந்து scores-ஓட average தான் உண்மையான performance.
கொஞ்சம் அதிக நேரம் ஆகும், ஆனா நம்பகமான result கிடைக்கும்.
Day 30 முடிஞ்சது! நாளைக்கு Day 31: Accuracy, Precision, Recall. Follow பண்ணுங்க!"""),
]
