# 🚀 Project Installation & Setup Guide

Indha project-ai pudhu system-la run panna, keela irukura steps-ah one-by-one follow pannunga.

### 📋 Prerequisites (Munnadiye irukka vendiyavai)
1.  **Python Installed?**: Unga system-la Python irukka nu check pannikonga. Illana [Download Python](https://www.python.org/downloads/) poyi install pannunga.
    *   *Important*: Install pannum podhu **"Add Python to PATH"** option-ah tick pannanum.
2.  **Internet Connection**: Models and libraries download aaga net venum.

---

### Step 1: Project-ah Copy Pannunga
Indha full project folder-ah (`sentimantal`) pen drive or zip panni pudhu system-ku kondu ponga.
Example: `D:\Projects\sentimantal` nu vachukonga.

### Step 2: Command Prompt Open Pannunga
1.  Start Menu poyi `cmd` nu type panni Enter thattunga.
2.  Project folder kulla poga indha command-ah type pannunga:
    ```cmd
    d:
    cd "D:\Projects\sentimantal"
    ```
    *(Unga folder path vera na, adhu thagunda madhiri maathi adinga)*

### Step 3: Virtual Environment Create Pannunga
Project dependencies-ah thaniya install panna oru environment create pannuvom.
```cmd
python -m venv venv
```

### Step 4: Environment Activate Pannunga
```cmd
venv\Scripts\activate
```
*Ippo command prompt-la `(venv)` nu munadi varum. Apdina success!*

### Step 5: Libraries Install Pannunga
Ella thevayana files-aiyum install panna:
```cmd
pip install -r requirements.txt
```
*(Idhu konjam neram aagum, yenna PyTorch and Transformers periya files)*

### Step 6: Secrets Setup (.env File)
Indha step romba mukkiyam! API Keys illama project work aagadhu.
1.  Project folder kulla `.env` nu oru file create pannunga (already irundha open pannunga).
2.  Keela irukura lines-ah adhula paste panni unga Original Keys-ah fill pannunga:

```text
# .env file content

# 1. YouTube API Key (Google Cloud Console)
YOUTUBE_API_KEY=unga_youtube_api_key_inge_podunga

# 2. Instagram Token (Graph API)
INSTAGRAM_ACCESS_TOKEN=unga_instagram_token_inge_podunga
INSTAGRAM_BUSINESS_ACCOUNT_ID=unga_account_id_inge_podunga

# 3. Twitter Token (Optional/Nitter)
TWITTER_BEARER_TOKEN=unga_twitter_token
```
*Note: `.env` file save pannum podhu "All Files" nu select panni save pannunga, `.txt` nu aaga koodadhu.*

### Step 7: Run the Application!
Ellam set aana piragu, indha command run pannunga:
```cmd
python run.py
```
**Wait pannunga!** First time run aagum podhu, AI Models (RoBERTa) download aagum. Idhuku 1-2 GB net theva padalam.

Oru link varum (e.g., `http://localhost:8501`), adhai click pannina Chrome-la Dashboard open aagidum! 🎉

---

### ❓ Common Errors & Solutions

*   **Error:** `'streamlit' is not recognized`
    *   **Solution:** Step 4 (Activate) pannala nu artham. `venv\Scripts\activate` kuduthutu thirumba try pannunga.

*   **Error:** `YouTube API Key Not Found`
    *   **Solution:** `.env` file seriya create pannala oru key thappa irukku. File name correct-ah `.env` nu irukkanum.

*   **Success!** Ippo neenga pudhu system-la mass kaatalam! 🔥
