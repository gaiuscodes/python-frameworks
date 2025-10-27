import pandas as pd

# =====================================
# 🧭 1. Load the dataset
# =====================================
print("🔄 Loading dataset...")
df = pd.read_csv(r"C:\Users\GAMERS\metadata.csv", low_memory=False)
print("✅ File loaded successfully!\n")

# =====================================
# 🔍 2. Basic Data Exploration
# =====================================
print("📊 Basic Data Exploration:")
print(f"Shape: {df.shape}")  # Dimensions (rows, columns)
print("\nData types:")
print(df.dtypes)
print("\nChecking missing values (top 10 columns):")
print(df.isnull().sum().sort_values(ascending=False).head(10))
print("\nDescriptive statistics for numeric columns:")
print(df.describe())
print("\nSample preview:")
print(df.head(), "\n")

# =====================================
# 🧹 3. Handle Missing Data
# =====================================
print("🧹 Handling missing data...")

# 3.1 Identify columns with many missing values
missing_percent = df.isnull().mean() * 100
print("Missing data percentage per column:")
print(missing_percent.sort_values(ascending=False))
print("\n")

# 3.2 Drop columns with >50% missing data
threshold = 50
cols_to_drop = missing_percent[missing_percent > threshold].index
if len(cols_to_drop) > 0:
    print(f"Dropping columns with more than {threshold}% missing values:")
    print(cols_to_drop)
    df.drop(columns=cols_to_drop, inplace=True)
    print(f"✅ Dropped {len(cols_to_drop)} columns.\n")
else:
    print("No columns exceeded the 50% missing threshold.\n")

# 3.3 Fill missing values in important columns
important_columns = ["title", "abstract", "journal", "authors", "publish_time"]
for col in important_columns:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

# 3.4 Verify cleaning results
print("🧠 Missing values after cleaning:")
print(df.isnull().sum().sort_values(ascending=False).head(10))
print("\n")

# =====================================
# 💾 4. Save Cleaned Dataset
# =====================================
output_path = r"C:\Users\GAMERS\metadata_cleaned.csv"
df.to_csv(output_path, index=False)
print(f"💾 Cleaned dataset saved successfully at: {output_path}")
print(f"✅ Final Shape after cleaning: {df.shape}\n")

# =====================================
# 🧮 5. Prepare Data for Analysis
# =====================================
print("🧮 Preparing data for analysis...")

# 5.1 Convert date column to datetime format
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    print("📅 Converted 'publish_time' to datetime format.")

# 5.2 Extract year from publication date
if "publish_time" in df.columns:
    df["publish_year"] = df["publish_time"].dt.year
    print("📆 Extracted 'publish_year' from publish_time.")

# 5.3 Create new columns
if "abstract" in df.columns:
    df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))
    print("📝 Added 'abstract_word_count' column.")

# 5.4 Preview the new columns
print("\n✨ Preview of new columns:")
print(df[["publish_time", "publish_year", "abstract_word_count"]].head())

# 5.5 Save the prepared version
prepared_output = r"C:\Users\GAMERS\metadata_prepared.csv"
df.to_csv(prepared_output, index=False)
print(f"\n💾 Prepared dataset saved successfully at: {prepared_output}")
print(f"✅ Final Shape after preparation: {df.shape}")

# =====================================
# 📊 6. Basic Analysis
# =====================================
print("\n📊 Performing basic analysis...")

# 6.1 Count papers by publication year
if "publish_year" in df.columns:
    year_counts = df["publish_year"].value_counts().sort_index()
    print("\n🗓️ Number of papers published per year:")
    print(year_counts)
else:
    print("\n⚠️ 'publish_year' column not found. Skipping yearly count.")

# 6.2 Identify top journals publishing COVID-19 research
if "journal" in df.columns:
    top_journals = df["journal"].value_counts().head(10)
    print("\n🏆 Top 10 Journals publishing COVID-19 research:")
    print(top_journals)
else:
    print("\n⚠️ 'journal' column not found. Skipping top journals.")

# 6.3 Find most frequent words in titles (simple word frequency)
if "title" in df.columns:
    print("\n🔤 Finding most frequent words in titles...")
    # Drop 'Unknown' and convert titles to lowercase
    titles = df["title"].dropna().astype(str).str.lower()
    # Split titles into words
    all_words = " ".join(titles).split()
    # Remove very short or meaningless words
    stop_words = {
        "the", "of", "and", "in", "to", "for", "a", "on", "with",
        "by", "at", "from", "an", "is", "as", "using", "covid-19",
        "study", "analysis", "research", "data"
    }
    filtered_words = [w for w in all_words if len(w) > 3 and w not in stop_words]
    
    # Count word frequencies
    from collections import Counter
    word_freq = Counter(filtered_words)
    
    print("\n🧾 Top 20 most frequent words in titles:")
    for word, count in word_freq.most_common(20):
        print(f"{word:<15} {count}")
else:
    print("\n⚠️ 'title' column not found. Skipping title word frequency analysis.")

# =====================================
# 📈 7. Create Visualizations
# =====================================
import matplotlib.pyplot as plt
from wordcloud import WordCloud

print("\n📈 Creating visualizations...")

# Set plot style
plt.style.use("seaborn-v0_8-darkgrid")

# 7.1 Plot number of publications over time
if "publish_year" in df.columns:
    plt.figure(figsize=(10, 6))
    df["publish_year"].value_counts().sort_index().plot(kind="bar", color="skyblue")
    plt.title("📅 Number of Publications Over Time", fontsize=14)
    plt.xlabel("Publication Year")
    plt.ylabel("Number of Papers")
    plt.tight_layout()
    plt.show()
    print("✅ Publication trend plotted successfully.")
else:
    print("⚠️ 'publish_year' column not found. Skipping year trend plot.")

# 7.2 Create a bar chart of top publishing journals
if "journal" in df.columns:
    top_journals = df["journal"].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    top_journals.plot(kind="bar", color="coral")
    plt.title("🏆 Top 10 Publishing Journals", fontsize=14)
    plt.xlabel("Journal")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
    print("✅ Top journals bar chart plotted successfully.")
else:
    print("⚠️ 'journal' column not found. Skipping journal plot.")

# 7.3 Generate a word cloud of paper titles
if "title" in df.columns:
    print("☁️ Generating word cloud from paper titles...")
    titles_text = " ".join(df["title"].dropna().astype(str))
    wordcloud = WordCloud(width=1000, height=500, background_color="white", colormap="plasma").generate(titles_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("☁️ Word Cloud of Paper Titles", fontsize=14)
    plt.tight_layout()
    plt.show()
    print("✅ Word cloud generated successfully.")
else:
    print("⚠️ 'title' column not found. Skipping word cloud.")

# 7.4 Plot distribution of paper counts by source
if "source_x" in df.columns:
    top_sources = df["source_x"].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    top_sources.plot(kind="bar", color="mediumseagreen")
    plt.title("📚 Distribution of Paper Counts by Source", fontsize=14)
    plt.xlabel("Source")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
    print("✅ Paper source distribution plotted successfully.")
else:
    print("⚠️ 'source_x' column not found. Skipping source distribution plot.")
