D = [
(31, "Accuracy, Precision, Recall", "Accuracy, precision and recall", "Accuracy alone can lie; precision and recall show the real picture.",
"""99 percent accuracy-ன்னா நல்ல model தானே? இல்லாம இருக்கலாம்! Day 31.
ஆயிரம் பேர்ல பத்து பேருக்கு மட்டும் ஒரு நோய் இருக்கு. எல்லாருக்கும் நோய் இல்லன்னு சொல்ற model-க்கு கூட 99 percent accuracy வரும். ஆனா அது ஒரு நோயாளியையும் கண்டுபிடிக்கல!
Precision: model நோய் இருக்குன்னு சொன்னவங்கள்ல, உண்மையில எத்தனை பேருக்கு இருக்கு?
Recall: உண்மையில நோய் இருக்கிறவங்கள்ல, எத்தனை பேரை model கண்டுபிடிச்சது?
நோய் கண்டுபிடிக்கிறதுல recall முக்கியம். Spam filter-ல precision முக்கியம்.
நாளைக்கு Day 32: Confusion Matrix. Follow பண்ணுங்க!"""),
(32, "Confusion Matrix", "Confusion matrix", "A 2x2 table showing right and wrong predictions of each kind.",
"""பேரே confusing, ஆனா idea ரொம்ப simple! Day 32: Confusion Matrix.
இது ஒரு நாலு கட்ட table.
True Positive: spam-ஐ spam-ன்னு சரியா சொன்னது.
True Negative: நல்ல mail-ஐ நல்லதுன்னு சரியா சொன்னது.
False Positive: நல்ல mail-ஐ spam-ன்னு தப்பா சொன்னது. உங்க interview call spam-க்கு போயிடும்!
False Negative: spam-ஐ நல்லதுன்னு விட்டது.
இந்த table பார்த்தா model எந்த மாதிரி தப்பு பண்ணுதுன்னு தெளிவா தெரியும். Precision, recall எல்லாம் இதுல இருந்து தான் கணக்கு போடுவோம்.
நாளைக்கு Day 33: F1 score, ROC-AUC. Follow பண்ணுங்க!"""),
(33, "F1 & ROC-AUC", "F1 score and ROC-AUC", "F1 balances precision and recall; AUC scores ranking quality.",
"""Precision வேணுமா, recall வேணுமா? ரெண்டும் வேணும்னா F1 score! Day 33.
F1 score precision-ஐயும் recall-ஐயும் சேர்த்து ஒரே number-ஆ குடுக்கும். ரெண்டுல ஒண்ணு கம்மியா இருந்தாலும் F1 கம்மியா ஆயிடும். அதனால cheat பண்ண முடியாது.
ROC-AUC வேற மாதிரி. Model positive examples-க்கு negative examples-ஐ விட அதிக score குடுக்குதான்னு பார்க்கும்.
AUC 1-ன்னா perfect. 0.5-ன்னா coin போடுற மாதிரி, ஒரு பயனும் இல்ல.
Imbalanced data-ல accuracy விட இந்த ரெண்டும் நம்பகமானது.
நாளைக்கு Day 34: Feature Engineering. Follow பண்ணுங்க!"""),
(34, "Feature Engineering", "Feature engineering", "Creating better input columns often beats a fancier model.",
"""Model-ஐ மாத்தாம accuracy-ஐ கூட்டணுமா? Feature Engineering! Day 34.
Raw data-ல இருந்து model-க்கு உதவுற புது columns உருவாக்குறது தான் feature engineering.
ஒரு order-ஓட date மட்டும் இருக்கு. அதுல இருந்து day of week, weekend-ஆ, festival season-ஆ-ன்னு புது features எடுக்கலாம். Sales predict பண்ண இது ரொம்ப உதவும்.
Height, weight-ல இருந்து BMI கணக்கு போடலாம்.
Domain knowledge தான் இங்க superpower. அந்த field-ஐ நல்லா புரிஞ்சவங்க நல்ல features உருவாக்குவாங்க.
நாளைக்கு Day 35: Missing values. Follow பண்ணுங்க!"""),
(35, "Missing Values", "Handling missing values", "Drop, fill with mean/median, or flag missing data.",
"""Real data-ல ஓட்டை இருக்கும்! Missing values-ஐ என்ன பண்றது? Day 35.
Form-ல சில பேர் age போடல, சில பேர் salary போடல. Model-க்கு empty value குடுத்தா error வரும்.
Option ஒண்ணு: அந்த rows-ஐ drop பண்ணலாம். ஆனா நிறைய data போயிடும்.
Option ரெண்டு: average அல்லது median-ஆல fill பண்ணலாம்.
Option மூணு: missing-ஆ இருந்ததுன்னு ஒரு புது column வச்சுக்கலாம். சில நேரம் value இல்லாததே ஒரு clue தான்.
Pandas-ல isnull, fillna வச்சு easy-ஆ பண்ணலாம்.
நாளைக்கு Day 36: Feature Scaling. Follow பண்ணுங்க!"""),
(36, "Feature Scaling", "Feature scaling", "Put features on a similar range so none dominates unfairly.",
"""Salary லட்சத்துல, age முப்பதுல. Model குழம்பிடும்! Day 36: Feature Scaling.
KNN, gradient descent மாதிரி methods-ல பெரிய numbers இருக்கிற feature தான் முக்கியம்னு model நினைச்சுடும்.
Fix: எல்லா features-ஐயும் ஒரே range-க்கு கொண்டு வரணும்.
Normalization: எல்லாத்தையும் zero-வுக்கும் one-க்கும் இடையில மாத்தும்.
Standardization: average zero, standard deviation one-ஆ மாத்தும்.
ஒரு முக்கியமான rule: scaling-ஐ training data-ல மட்டும் fit பண்ணணும், test data-ல இல்ல.
Decision trees-க்கு scaling தேவையில்ல.
நாளைக்கு Day 37: Categorical data encoding. Follow பண்ணுங்க!"""),
(37, "Encoding Categories", "Encoding categorical data", "Turn text categories into numbers with label or one-hot encoding.",
"""Model-க்கு Chennai, Madurai எல்லாம் புரியாது. Numbers தான் புரியும்! Day 37.
Text categories-ஐ numbers-ஆ மாத்துறது தான் encoding.
Label encoding: Chennai ஒண்ணு, Madurai ரெண்டு, Coimbatore மூணு. ஆனா பிரச்சனை, Coimbatore Chennai-ஐ விட பெருசுன்னு model நினைக்கும்.
One-hot encoding: ஒவ்வொரு city-க்கும் ஒரு column. அந்த city-ன்னா 1, இல்லன்னா 0. இப்போ எந்த order-உம் இல்ல.
Small, medium, large மாதிரி order இருக்கிற categories-க்கு label encoding சரி.
நாளைக்கு Day 38: Data Leakage. Follow பண்ணுங்க!"""),
(38, "Data Leakage", "Data leakage", "When test information sneaks into training, scores look fake-good.",
"""Model 99 percent accuracy காட்டுது, ஆனா real world-ல fail ஆகுது. காரணம்: Data Leakage! Day 38.
Exam paper leak ஆன மாதிரி. Answer தெரிஞ்ச தகவல் training-க்குள்ள வந்துடுச்சு.
Example: ஒருத்தர் loan திருப்பி கட்டுவாரான்னு predict பண்ணணும். ஆனா features-ல late payment fine column இருக்கு. அது loan முடிஞ்ச அப்புறம் தான் தெரியும்! Prediction நேரத்துல அது கிடைக்காது.
இன்னொரு example: split பண்றதுக்கு முன்னாடி முழு data-வையும் scale பண்றது.
Too good to be true-ன்னா, leakage-ஆ இருக்கலாம்.
நாளைக்கு Day 39: Hyperparameter Tuning. Follow பண்ணுங்க!"""),
(39, "Hyperparameter Tuning", "Hyperparameter tuning", "Settings you choose before training; search them to get the best model.",
"""Model தானா கத்துக்காத settings இருக்கு. அதுக்கு பேர் Hyperparameters! Day 39.
Weights-ஐ model training-ல கத்துக்கும். ஆனா எத்தனை trees, tree எவ்வளவு ஆழம், learning rate எவ்வளவு – இதெல்லாம் நாம தான் முடிவு பண்ணணும்.
Car-ல seat, mirror adjust பண்ற மாதிரி.
Grid search: எல்லா combinations-ஐயும் try பண்ணும். Slow ஆனா முழுசா.
Random search: random-ஆ சில combinations try பண்ணும். பெரும்பாலும் fast-ஆ நல்ல result.
எப்பவுமே validation data-ல தான் compare பண்ணணும், test data-ல இல்ல.
நாளைக்கு Day 40: Scikit-learn. Follow பண்ணுங்க!"""),
(40, "Scikit-learn", "Scikit-learn in 60 seconds", "The go-to Python library for classic ML with one simple API.",
"""Classic ML-க்கு ஒரே library: Scikit-learn! Day 40.
Linear regression, decision tree, random forest, SVM, K-means – எல்லாமே இதுல ready.
பெரிய plus: எல்லா models-உம் ஒரே மாதிரி use பண்ணலாம். fit-ன்னு சொன்னா train ஆகும், predict-ன்னு சொன்னா answer தரும். Model மாத்தணும்னா ஒரே line மாத்தினா போதும்.
Train test split, scaling, encoding, cross-validation, metrics – எல்லாமே இதுலயே இருக்கு.
Pipeline வச்சு எல்லா steps-ஐயும் ஒரே chain-ஆ கோர்க்கலாம். Leakage-உம் தவிர்க்கலாம்.
Day 40 முடிஞ்சது! நாளைக்கு Day 41: XGBoost. Follow பண்ணுங்க!"""),
]
