
import streamlit as st
import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# ---------- Sample Data (Simulated) ----------
sample_mentions = [
    {"platform": "Twitter", "text": "LeapScholar helped me get my visa approval so smoothly!", "likes": 120},
    {"platform": "Reddit", "text": "Not happy with LeapScholar’s delay in response.", "likes": 45},
    {"platform": "LinkedIn", "text": "Great mentorship from LeapScholar during my IELTS prep!", "likes": 230},
    {"platform": "Twitter", "text": "LeapScholar is becoming a go-to for study abroad students.", "likes": 80},
    {"platform": "Quora", "text": "Does LeapScholar really provide free counseling?", "likes": 20},
    {"platform": "Google News", "text": "LeapScholar raises funding to expand abroad education services.", "likes": 150},
]

# Simple sentiment classifier (keyword based for prototype)
def get_sentiment(text: str) -> str:
    positive_words = ["great", "good", "helped", "smoothly", "approval", "go-to", "mentorship", "raises"]
    negative_words = ["delay", "not happy", "bad", "problem", "issue"]
    text_l = text.lower()
    score = sum(w in text_l for w in positive_words) - sum(w in text_l for w in negative_words)
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

# Create DataFrame
df = pd.DataFrame(sample_mentions)
df["sentiment"] = df["text"].apply(get_sentiment)

# ---------- Streamlit App ----------
st.set_page_config(page_title="LeapScholar Brand Monitor", layout="wide")

st.title("📊 LeapScholar Brand Perception Monitor")
st.markdown("A quick dashboard to help our Head of Marketing track brand sentiment, top conversations, and trends.")

# Sidebar filters
st.sidebar.header("Filters")
platforms = sorted(df["platform"].unique().tolist())
selected_platforms = st.sidebar.multiselect("Platforms", platforms, default=platforms)
df_view = df[df["platform"].isin(selected_platforms)]

# Sentiment Distribution
st.subheader("1️⃣ Sentiment Snapshot")
sentiment_counts = df_view["sentiment"].value_counts()
st.bar_chart(sentiment_counts)

# Top Conversations
st.subheader("2️⃣ Top Conversations")
top_n = st.slider("How many top posts?", min_value=3, max_value=10, value=3, step=1)
top_posts = df_view.sort_values(by="likes", ascending=False).head(top_n)
for _, row in top_posts.iterrows():
    st.markdown(f"**Platform:** {row['platform']} | 👍 {row['likes']}")
    st.info(f"""{row['text']}

**Sentiment:** *{row['sentiment']}*""")

# Emerging Trends (Word Cloud)
st.subheader("3️⃣ Emerging Trends")
all_text = " ".join(df_view["text"].tolist())
if all_text.strip():
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_text)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.write("No text to generate word cloud.")

# Alerts
st.subheader("4️⃣ Alerts")
negative_mentions = df_view[df_view["sentiment"] == "Negative"]
if len(negative_mentions) > 0:
    st.error(f"⚠️ {len(negative_mentions)} negative mentions detected. Please review quickly!")
else:
    st.success("✅ No negative mentions detected today.")

st.caption("Prototype: Simulated data + simple keyword sentiment. Swap in real APIs later.")
