D = [
(11, "Vectors", "Vectors in AI", "A vector is a list of numbers; AI turns everything into vectors.",
"""AI-க்கு உலகமே numbers தான்! அதுக்கு முதல் படி Vectors. Day 11.
Vector-ன்னா ஒரு list of numbers. அவ்வளவு தான்.
ஒரு student-ஐ vector-ஆ சொல்லலாம்: வயசு, height, marks. மூணு numbers, ஒரு vector.
ஒரு photo-வும் vector தான். ஒரு வார்த்தையும் vector-ஆ மாத்தலாம்.
ரெண்டு vectors பக்கத்துல இருந்தா, அந்த ரெண்டு விஷயங்களும் similar-ன்னு அர்த்தம். King, Queen ரெண்டு வார்த்தைகளோட vectors பக்கத்து பக்கத்துல இருக்கும்.
ChatGPT-ல இருந்து Netflix recommendation வரைக்கும் எல்லாமே vectors-ல தான் ஓடுது.
நாளைக்கு Day 12: Matrices. Follow பண்ணுங்க!"""),
(12, "Matrices", "Matrices in AI", "A matrix is a table of numbers; neural networks are mostly matrix multiplication.",
"""Neural network உள்ள என்ன நடக்குது தெரியுமா? பெரும்பாலும் Matrix multiplication தான்! Day 12.
Matrix-ன்னா numbers-ஓட table. Rows, columns.
ஒரு black and white photo ஒரு matrix. ஒவ்வொரு pixel-உம் ஒரு number.
நூறு students-ஓட marks table-உம் ஒரு matrix.
Neural network-ல input vector-ஐ ஒரு weights matrix-ஓட multiply பண்ணுவோம். அது தான் ஒரு layer-ஓட வேலை.
GPU-க்கள் இந்த matrix multiplication-ஐ ஒரே நேரத்துல லட்சக்கணக்கா பண்ணும். அதனால தான் AI-க்கு GPU தேவை.
நாளைக்கு Day 13: Probability. Follow பண்ணுங்க!"""),
(13, "Probability", "Probability in AI", "AI rarely says yes or no; it gives probabilities.",
"""AI எப்பவுமே நிச்சயமா சொல்லாது. Chance தான் சொல்லும்! Day 13: Probability.
Probability-ன்னா ஒரு விஷயம் நடக்க எவ்வளவு chance இருக்குன்னு சொல்றது. Zero-ல இருந்து one வரைக்கும்.
Coin போட்டா head வர chance பாதி. அதாவது 0.5.
Image model ஒரு photo பார்த்து, இது பூனை 92 percent, நாய் 8 percent-ன்னு சொல்லும்.
ChatGPT-உம் அப்படித்தான். அடுத்த வார்த்தை எதுவா இருக்க அதிக chance-ன்னு கணக்கு போட்டு எழுதுது.
Weather forecast-ல மழை வர 70 percent chance-ன்னு சொல்றதும் probability தான்.
நாளைக்கு Day 14: Statistics basics. Follow பண்ணுங்க!"""),
(14, "Mean, Median, Std", "Statistics basics", "Mean, median and standard deviation summarise data quickly.",
"""Data-வை ஒரே பார்வையில புரிஞ்சுக்க மூணு numbers போதும்! Day 14.
Mean – average. எல்லா values-ஐயும் கூட்டி, எண்ணிக்கையால வகுக்கணும்.
Median – நடுவுல இருக்கிற value. Sort பண்ணி நடு number எடுக்கணும்.
ஒரு office-ல ஒன்பது பேருக்கு முப்பதாயிரம் சம்பளம், CEO-க்கு பத்து லட்சம்-ன்னா, average ரொம்ப அதிகமா காட்டும். Median தான் உண்மையை சொல்லும்.
Standard deviation – values எவ்வளவு பரவியிருக்குன்னு சொல்லும். Small-ஆ இருந்தா எல்லாம் average பக்கத்துல இருக்கு.
நாளைக்கு Day 15: Derivatives, அதாவது slope. Follow பண்ணுங்க!"""),
(15, "Slope & Derivatives", "Derivatives made simple", "A derivative tells which direction and how fast something changes.",
"""Calculus-ன்னா பயமா? தேவையில்ல. AI-க்கு ஒரே ஒரு idea போதும்: Slope! Day 15.
ஒரு மலை மேல நிக்கிறீங்க. எந்த பக்கம் சரிவா இருக்கு, எவ்வளவு சரிவுன்னு சொல்றது தான் slope. Math-ல இதை derivative-ன்னு சொல்லுவோம்.
AI model-ல ஒரு error number இருக்கும். Weights-ஐ கொஞ்சம் மாத்தினா error கூடுமா குறையுமான்னு derivative சொல்லும்.
அதை வச்சு, error குறையுற திசையில weights-ஐ நகர்த்துவோம்.
Formulas எல்லாம் PyTorch தானே கணக்கு போடும். நீங்க idea மட்டும் புரிஞ்சா போதும்.
நாளைக்கு Day 16: Gradient Descent. Follow பண்ணுங்க!"""),
(16, "Gradient Descent", "Gradient descent", "Models learn by taking small steps downhill on the error.",
"""AI எப்படி கத்துக்குது? ஒரே பதில்: Gradient Descent! Day 16.
கண்ணை கட்டிக்கிட்டு மலையில இருந்து கீழ இறங்கணும்னு வைங்க. காலால தடவி பார்த்து, எந்த பக்கம் சரிவோ அந்த பக்கம் ஒரு அடி வைப்பீங்க. திரும்ப திரும்ப.
Model-உம் அதே தான். Error தான் மலை. Slope பார்த்து, weights-ஐ கொஞ்சம் கொஞ்சமா மாத்தி, கீழ இறங்கும்.
ஒவ்வொரு அடியோட size-ஐ learning rate-ன்னு சொல்லுவோம். ரொம்ப பெருசா இருந்தா தாண்டி போயிடும். ரொம்ப சின்னதா இருந்தா ரொம்ப slow.
நாளைக்கு Day 17: Linear Regression. Follow பண்ணுங்க!"""),
(17, "Linear Regression", "Linear regression", "Fit a straight line through data to predict a number.",
"""ML-ல முதல் model, ரொம்ப simple model: Linear Regression. Day 17.
வீட்டோட size கூடினா விலையும் கூடும். இந்த data points-ஐ graph-ல போட்டு, எல்லாத்துக்கும் பக்கத்துல போற ஒரு straight line வரையறது தான் linear regression.
அந்த line கிடைச்சா, புது வீட்டோட size குடுத்தா விலையை சொல்லிடும்.
Line-ஓட slope, அது எங்க ஆரம்பிக்குது – இந்த ரெண்டு numbers-ஐ தான் model கத்துக்குது. Gradient descent வச்சு.
Sales forecast, salary prediction மாதிரி numbers predict பண்ண இது தான் starting point.
நாளைக்கு Day 18: Loss function. Follow பண்ணுங்க!"""),
(18, "Loss Function", "Loss function and MSE", "Loss measures how wrong the model is; training makes it smaller.",
"""Model எவ்வளவு தப்பா இருக்குன்னு எப்படி அளக்குறது? Loss function! Day 18.
Model சொன்ன answer-க்கும் உண்மையான answer-க்கும் இடையில இருக்கிற வித்தியாசம் தான் error.
எல்லா examples-ஓட error-ஐயும் சேர்த்து ஒரே number-ஆ சொல்றது தான் loss.
Numbers predict பண்ணும்போது MSE use பண்ணுவோம். Mean Squared Error. ஒவ்வொரு error-ஐயும் square பண்ணி average எடுப்போம். பெரிய தப்புக்கு பெரிய தண்டனை.
Training முழுக்க ஒரே goal தான்: இந்த loss-ஐ குறைக்கணும்.
நாளைக்கு Day 19: Logistic Regression. Follow பண்ணுங்க!"""),
(19, "Logistic Regression", "Logistic regression", "Despite the name, it classifies: it outputs a yes/no probability.",
"""பேர்ல regression இருக்கு, ஆனா வேலை classification! Day 19: Logistic Regression.
இந்த mail spam-ஆ இல்லையா? இந்த customer loan திருப்பி கட்டுவாரா மாட்டாரா? இப்படி yes or no கேள்விகளுக்கு இது use ஆகும்.
Straight line-க்கு பதிலா S shape curve use பண்ணும். அதுக்கு sigmoid-ன்னு பேர்.
Output எப்பவுமே zero-வுக்கும் one-க்கும் இடையில இருக்கும். அதாவது ஒரு probability.
0.5-க்கு மேல இருந்தா yes, கீழ இருந்தா no.
Simple, fast, explain பண்ணவும் easy. Banks இன்னும் இதை use பண்றாங்க.
நாளைக்கு Day 20: Classification vs Regression. Follow பண்ணுங்க!"""),
(20, "Classification vs Regression", "Classification vs regression", "Regression predicts a number; classification predicts a category.",
"""Supervised learning-ல ரெண்டு வகை கேள்வி தான். Day 20-ல பார்க்கலாம்!
Regression: answer ஒரு number. நாளைக்கு temperature எவ்வளவு? இந்த வீட்டோட விலை என்ன? இந்த படம் எவ்வளவு collection பண்ணும்?
Classification: answer ஒரு category. இந்த photo பூனையா நாயா? இந்த mail spam-ஆ? இந்த review positive-ஆ negative-ஆ?
ஒரு problem பார்த்தவுடனே, answer number-ஆ category-ஆன்னு கேளுங்க. அதை வச்சு தான் model-உம் loss-உம் choose பண்ணுவோம்.
Day 20 முடிஞ்சது! நாளைக்கு Day 21: KNN. Follow பண்ணுங்க!"""),
]
