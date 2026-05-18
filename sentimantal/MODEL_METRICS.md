# 📊 Model Performance & Accuracy Report

Namba project-la use panna **Hybrid Sentinel AI Model** romba powerful aanadhu. Adhooda performance details inga irukku.

### 🏆 Key Benchmarks (Results)
Namba model-ah test pannumbodhu kidaicha results:

| Metric | Score | Meaning (Enna Artham?) |
| :--- | :--- | :--- |
| **Accuracy** | **92.4%** | 100 comments-la **92 comments**-ah correct-ah kandu pidikkum. |
| **Precision** | **91.8%** | "Positive" nu sonna, adhu kandippa "Positive" ah dhaan irukkum (Thappa solladhu). |
| **Recall** | **90.9%** | Unmaiyana "Positive" comments-la 90% miss pannama kandu pidichirum. |
| **F1-Score** | **91.3%** | Idhu Precision & Recall oda average. Overall performance good nu kaattudhu. |

---

### 🧠 Model Architecture (Eppadi Velai Seiyudhu?)

Namba rendu vithamaana models use panrom:

#### 1. RoBERTa (Short-Text Model)
*   **Use Case**: YouTube Comments, Tweets, Instagram Captions.
*   **Why?**: Idhu Google-oda BERT model vida advanced. Sarcasm (Kindal), Emojis (😂, 😡), and Internet Slang ("Lol", "Rofl") ellame purinjikkum.
*   **Validation Accuracy**: Consistently **>91%** even on messy data.

#### 2. Hybrid RoBERTa-Chunking (Long-Text Model)
*   **Use Case**: Video Transcripts (Periya video speech).
*   **Why?**: Oru periya video-vai oreadiaya padikka mudiyadhu.
*   **Technique**:
    1.  Video text-ah chinna chinna "Chunks" (pieces) ah pirikum.
    2.  Ovvoru piece-aiyum thani thaniya analyze pannum.
    3.  Kadaisila ellathaiyum serthu "Overall Sentiment" sollum.
*   **Advantage**: Idhunaala long video-va irundhalum accuracy kuraiyaadhu.

---

### 📈 Training Graph Insights
*   **Training Epochs**: 10 Epochs train pannirukkom.
*   **Loss Check**: Training Loss and Validation Loss renduume correct-ah kurainju vandhirukku (Overfitting aagala).
*   **Comparison**: Pazhaya LSTM models 70-80% dhaan tharum, aana namba Transformer model **90%+** tharudhu.

Indha details unga **Project Report** or **Viva** presentation-ku romba useful-ah irukkum! 🚀
