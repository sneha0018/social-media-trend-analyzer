# stream_sim.py

from analyzer import TrendAnalyzer

analyzer = TrendAnalyzer()

# Read messages from file
with open("examples/messages.txt", "r", encoding="utf-8") as file:
    messages = file.readlines()

for msg in messages:
    msg = msg.strip()
    if msg:
        analyzer.process_message(msg)

# Get results
top_words = analyzer.get_top_words()
top_hashtags = analyzer.get_top_hashtags()
suggestions = analyzer.get_prefix_suggestions("cr")

# --------- Clean Output ---------
print("\n🔥 TREND ANALYSIS RESULT 🔥\n")

print("🏆 Top Trending Words:")
for word, freq in top_words:
    print(f"• {word} ({freq})")

print("\n🏷️ Trending Hashtags:")
if top_hashtags:
    print(" ", " ".join([tag for tag, _ in top_hashtags]))
else:
    print(" No hashtags found")

print("\n✨ Suggestions (Prefix: \"cr\")")
if suggestions:
    for word, _ in suggestions:
        print(word)
else:
    print("No suggestions")

print("\n----------------------------------------------------\n")
