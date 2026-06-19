# 🎮 PUBG Gaming Winner Prediction

> A Machine Learning + Streamlit web app that predicts your final placement in PUBG using match statistics like kills, damage, boosts, and walk distance.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)

---

## 📌 About The Project

Can AI predict your PUBG rank before the match ends? This project uses real PUBG match data and player statistics to train an ML model that predicts your final placement — built with an interactive Streamlit web app so anyone can try it instantly!!

---

## 🎯 Features

- 🔢 Input your match stats — Kills, Walk Distance, Boosts, Weapons, Damage
- 🤖 ML model predicts your final placement instantly
- 🎨 Beautiful dark-themed Streamlit UI
- 📊 Trained on real PUBG match dataset

---

## 🧠 How It Works

1. **Input**: Player match stats (kills, damage, boosts, walk distance, weapons)
2. **Model**: Pre-trained ML model (`pubg_model.pkl`)
3. **Output**: Predicted final placement / win probability

---

## 🏗️ Project Structure

```
gaming-winner-prediction/
│
├── app.py                  # Streamlit web app
├── main.py                 # ML model training script
├── pubg_model.pkl          # Trained model (saved)
├── pubg_train.csv          # PUBG match dataset
├── requirements.txt        # Dependencies
└── README.md
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Scikit-learn | ML model training |
| Streamlit | Interactive web app |
| Pandas | Data manipulation |
| Pickle | Model saving & loading |

---

## 🚀 How To Run Locally

```bash
# Clone the repo
git clone https://github.com/Abubakar-2004/gaming-winner-prediction.git
cd gaming-winner-prediction

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Then open your browser at `http://localhost:8501` 🎮

---

## 📸 App Preview

> Enter your match stats using the sliders and get your predicted placement instantly!

---

## 🌱 Future Improvements

- [ ] Deploy on Streamlit Cloud (free hosting!)
- [ ] Add more features (headshots, vehicle distance, team kills)
- [ ] Show win probability as percentage
- [ ] Add player comparison feature

---

## 👤 Author

**Abubakar J** — AI Engineer / AI Agentic Engineer 
- GitHub: [@Abubakar-2004](https://github.com/Abubakar-2004)
- LinkedIn: [linkedin.com/in/abubakar-j](https://linkedin.com/in/abubakar-j)
- Email: abubakarmca1@gmail.com

⭐ *Star this repo if you liked it!*
