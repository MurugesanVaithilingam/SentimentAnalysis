# 🧠 How Sentiment Analysis Works? (Logic Explained)

Indha project eppadi oru sentence-ah "Positive" or "Negative" nu kandupudikkudhu? Adhukkaana secret inga irukku.

Namba system **"Hybrid Technology"** (Rendu vithamaana moolai) use pannudhu.

### 1. The Main Brain: RoBERTa (Deep Learning)
Idhu oru Human brain maari yosikkum. Verum vaarthaiyai mattum paakkaadhu, **meaning-ah purinjikkum**.

*   **Example 1**: "The movie was not bad at all."
    *   *System Yosikkum*: "Not bad" apdina "Good" nu artham.
    *   *Result*: ✅ **Positive**
*   **Example 2**: "Great, I lost my wallet again." (Sarcasm/Kindal)
    *   *System Yosikkum*: "Great" nu sonnalum, "Lost wallet" nu solradhaala idhu sogam.
    *   *Result*: ❌ **Negative**

### 2. The Assistant: VADER (Rule-Based)
Idhu oru Dictionary maari. Ovvoru vaarthaikkum oru "Score" vachirukkum.

*   **Good Words**: Love (+3), Awesome (+4), Happy (+2)
*   **Bad Words**: Hate (-3), Worst (-4), Sad (-2)
*   **Logic**: Indha scores ellathaiyum kooti kazhichu paakkum.
    *   Total > 0.05 ➔ **Positive**
    *   Total < -0.05 ➔ **Negative**

---

### ⚙️ Namba Project-la Rendum Serndhu Epdi Velai Seiyudhu?

Ovvoru Comment-um indha process vazhiya pogum:

**Step 1: First RoBERTa kitta kekkum.**
> *"Indha comment nalla irukka?"*
> *   RoBERTa: "Aama super" ➔ **Final: Positive**
> *   RoBERTa: "Mosam" ➔ **Final: Negative**

**Step 2: Oruvelai RoBERTa "Neutral" nu sonna...**
> System udane VADER kitta Cross-Check pannum.
> *"Dei VADER, nee check pannu, edhavadhu emotions irukka?"*
> *   VADER: "Illa bro, idhu verum news dhaan" ➔ **Final: Neutral**
> *   VADER: "Yov! Idhula 'Dead', 'Crisis' nu words irukku!" ➔ **OVERRIDE: Negative**

### 🎯 Special Logic for Transcripts (Video Audio)
YouTube video transcript romba perusa irukkum. Adhula 80% neram "Welcome", "Subscribe", "Topic details" dhaan irukkum. (Idhu Neutral).

Aana namba **"Sensitivity Rule"** vechurukkom:
*   Video full-ah Neutral-ah irundhualum, adhula **18% Negative vishayam** pesi irundhaale...
*   System adhai **"NEGATIVE VIDEO"** nu declare pannidum.
*   *Adhanaala dhaan Death videos ippo correct-ah Negative nu varudhu.*

---
**Summary:**
*   Human maari yosikka **RoBERTa**.
*   Vitta kuraya kandupudikka **VADER**.
*   Strict decision edukka **Sensitivity Rule**.
