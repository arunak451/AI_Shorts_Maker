D = [
(41, "Gradient Boosting", "Gradient boosting and XGBoost", "Trees built one after another, each fixing the previous one's mistakes.",
"""Kaggle competitions-ல அடிக்கடி ஜெயிக்கிற model: XGBoost! Day 41.
Random forest-ல trees ஒரே நேரத்துல தனித்தனியா வளரும். Boosting-ல ஒண்ணுக்கு அப்புறம் ஒண்ணு.
முதல் tree ஒரு prediction பண்ணும். அது பண்ண தப்புகளை மட்டும் சரி பண்ண ரெண்டாவது tree கத்துக்கும். அப்புறம் மூணாவது. இப்படி நூறு tree.
ஒரு student ஒவ்வொரு test-லயும் தப்பான கேள்விகளை மட்டும் திரும்ப படிக்கிற மாதிரி.
XGBoost, LightGBM, CatBoost எல்லாம் இதோட fast versions.
Table data-க்கு இன்னும் இது தான் king.
நாளைக்கு Day 42: Ensemble methods. Follow பண்ணுங்க!"""),
(42, "Ensembles", "Ensemble methods", "Combining several models usually beats any single one.",
"""ஒரு model-ஐ விட பல models சேர்ந்தா strong! Day 42: Ensembles.
Quiz show-ல audience poll ஞாபகம் இருக்கா? ஒருத்தர் தப்பா சொல்லலாம், ஆனா நூறு பேரோட majority பெரும்பாலும் சரியா இருக்கும்.
Bagging: ஒரே மாதிரி models-ஐ data-வோட வேற வேற பகுதிகள்ல train பண்ணி vote போட வைக்கிறது. Random forest ஒரு example.
Boosting: ஒண்ணோட தப்பை அடுத்தது சரி பண்றது. XGBoost.
Stacking: வேற வேற models-ஓட answers-ஐ இன்னொரு model-க்கு குடுத்து final முடிவு எடுக்க வைக்கிறது.
நாளைக்கு Day 43: Recommendation Systems. Follow பண்ணுங்க!"""),
(43, "Recommendation Systems", "How recommendations work", "Recommend items from similar users or similar items.",
"""Netflix, YouTube, Amazon எப்படி உங்களுக்கு பிடிச்சதை கரெக்டா காட்டுது? Day 43.
Collaborative filtering: உங்களை மாதிரியே படம் பார்க்கிறவங்க வேற என்ன பார்த்தாங்க? அதை உங்களுக்கு suggest பண்ணும்.
Content-based filtering: நீங்க action movies பார்த்தீங்கன்னா, அதே மாதிரி genre, அதே hero படங்களை காட்டும்.
இன்னைக்கு பெரும்பாலான apps ரெண்டையும் சேர்த்து, deep learning வச்சு use பண்றாங்க. நீங்க எவ்வளவு நேரம் பார்த்தீங்க, skip பண்ணீங்களா – எல்லாமே signals.
நீங்க இந்த video-வை பார்க்கிறதே ஒரு recommendation system-னால தான்!
நாளைக்கு Day 44: Anomaly Detection. Follow பண்ணுங்க!"""),
(44, "Anomaly Detection", "Anomaly detection", "Spot rare, unusual data points such as fraud.",
"""உங்க card-ல நடு ராத்திரி வெளிநாட்டுல ஒரு transaction. Bank உடனே block பண்ணுது. எப்படி? Day 44.
அதுக்கு பேர் anomaly detection. சாதாரணமா இருக்கிறதை கத்துக்கிட்டு, வித்தியாசமா இருக்கிறதை கண்டுபிடிக்கிறது.
நீங்க வழக்கமா Chennai-ல சின்ன amounts செலவு பண்றீங்க. திடீர்னு பெரிய amount, வேற country. Model இது normal இல்லன்னு flag பண்ணும்.
Fraud detection, machine breakdown முன்னாடியே கண்டுபிடிக்கிறது, server hacking கண்டுபிடிக்கிறது – எல்லா இடத்துலயும் இது use ஆகுது.
Isolation Forest ஒரு popular method.
நாளைக்கு Day 45: Time Series. Follow பண்ணுங்க!"""),
(45, "Time Series", "Time series forecasting", "Data ordered in time, used to forecast the future.",
"""நாளைக்கு sales எவ்வளவு? அடுத்த வாரம் மழை வருமா? Time series! Day 45.
நேரத்தோட order-ல இருக்கிற data தான் time series. Daily sales, stock price, temperature.
இங்க மூணு விஷயம் பார்ப்போம். Trend: நீண்ட நாள்ல மேல போகுதா கீழ போகுதா. Seasonality: Diwali, Pongal-க்கு ஒவ்வொரு வருஷமும் sales கூடுற மாதிரி repeat ஆகுற pattern. Noise: random ஏற்ற இறக்கம்.
முக்கியமான rule: எதிர்காலத்தை வச்சு train பண்ணக்கூடாது. பழசுல train, புதுசுல test.
ARIMA, Prophet, LSTM மாதிரி models use பண்ணுவோம்.
நாளைக்கு Day 46: Perceptron. Deep learning ஆரம்பம்! Follow பண்ணுங்க!"""),
(46, "The Perceptron", "The perceptron", "One artificial neuron: weighted inputs, a sum, and a decision.",
"""இன்னைக்கு deep learning ஆரம்பிக்குது! முதல் brick: Perceptron. Day 46.
Perceptron-ன்னா ஒரு single artificial neuron.
இன்னைக்கு வெளிய போகலாமா? மழை வருமா, friends வர்றாங்களா, காசு இருக்கா – மூணு inputs. ஒவ்வொண்ணுக்கும் ஒரு importance, அதாவது weight.
Inputs-ஐ weights-ஓட multiply பண்ணி கூட்டுவோம். Total ஒரு limit-ஐ தாண்டினா yes, இல்லன்னா no.
1958-லயே இது கண்டுபிடிக்கப்பட்டது. ஒரு neuron-ஆல simple முடிவுகள் மட்டும் எடுக்க முடியும். நிறைய neurons சேர்ந்தா தான் magic!
நாளைக்கு Day 47: Neural Network layers. Follow பண்ணுங்க!"""),
(47, "Neural Network Layers", "Neural network layers", "Input, hidden and output layers stack neurons into a network.",
"""ஒரு neuron போதாது. ஆயிரக்கணக்கான neurons-ஐ layers-ஆ அடுக்கினா? Neural Network! Day 47.
Input layer: data உள்ள வர்ற இடம். ஒரு photo-ஓட pixels.
Hidden layers: நடுவுல இருக்கிற layers. இங்க தான் கத்துக்கிறது நடக்குது. முதல் layers edges, lines கண்டுபிடிக்கும். அடுத்தது கண், மூக்கு. கடைசியா முழு முகம்.
Output layer: final answer. இது பூனை, இது நாய்.
நிறைய hidden layers இருந்தா அது deep network. அதனால தான் deep learning-ன்னு பேர்.
நாளைக்கு Day 48: Activation Functions. Follow பண்ணுங்க!"""),
(48, "Activation Functions", "Activation functions", "Non-linear functions like ReLU let networks learn curves.",
"""Activation function இல்லன்னா, நூறு layers இருந்தாலும் ஒரு straight line தான்! Day 48.
ஒவ்வொரு neuron-உம் கூட்டி முடிச்ச அப்புறம் ஒரு சின்ன function வழியா போகும். அது தான் activation function.
ReLU: negative-ஆ இருந்தா zero, positive-ஆ இருந்தா அப்படியே. Simple, fast, இன்னைக்கு அதிகமா use ஆகுறது.
Sigmoid: எதையும் zero-வுக்கும் one-க்கும் இடையில மாத்தும். Probability-க்கு.
Softmax: பல classes-க்கு probabilities குடுக்கும், மொத்தம் one வரும்.
இந்த non-linearity தான் network-ஐ curves, complex patterns கத்துக்க வைக்குது.
நாளைக்கு Day 49: Backpropagation. Follow பண்ணுங்க!"""),
(49, "Backpropagation", "Backpropagation", "Send the error backwards to find how each weight should change.",
"""Neural network எப்படி தன் தப்பை சரி பண்ணுது? Backpropagation! Day 49.
முதல்ல forward pass: input உள்ள போய், layers வழியா, ஒரு answer வரும்.
Answer தப்பா இருந்தா, loss கணக்கு போடுவோம்.
அப்புறம் backward pass: அந்த error-ஐ கடைசி layer-ல இருந்து முதல் layer வரைக்கும் பின்னாடி அனுப்புவோம். ஒவ்வொரு weight-உம் இந்த தப்புக்கு எவ்வளவு காரணம்னு கணக்கு போடும்.
Cricket team தோத்த அப்புறம், ஒவ்வொரு player-உம் எவ்வளவு பொறுப்புன்னு analyse பண்ற மாதிரி.
அப்புறம் gradient descent வச்சு weights update.
நாளைக்கு Day 50: Epochs, batch size, learning rate. Follow பண்ணுங்க!"""),
(50, "Epochs & Batches", "Epochs, batch size and learning rate", "The three key training settings explained.",
"""Halfway! Day 50. Training-ல அடிக்கடி வர்ற மூணு words.
Epoch: முழு training data-வையும் model ஒரு தடவை பார்த்தா, அது ஒரு epoch. ஒரு book-ஐ ஒரு தடவை முழுசா படிச்ச மாதிரி. பொதுவா பல epochs ஓட்டுவோம்.
Batch size: ஒரே நேரத்துல எத்தனை examples பார்த்து weights update பண்றோம். 32, 64 மாதிரி. GPU memory-ஐ பொறுத்து.
Learning rate: ஒவ்வொரு update-லயும் எவ்வளவு பெரிய அடி வைக்கிறோம். ரொம்ப அதிகம்னா jump பண்ணிடும், ரொம்ப கம்மின்னா slow.
50 நாள் ஆச்சு! நாளைக்கு Day 51: Optimizers, Adam. Follow பண்ணுங்க!"""),
]
