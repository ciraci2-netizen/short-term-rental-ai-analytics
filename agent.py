from dotenv import load_dotenv
import os
import pandas as pd
import warnings
from datetime import datetime

# Load environment variables
load_dotenv()

# LangSmith configuration (NO hardcoded keys)
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "short-term-rental-analysis"

# Suppress warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

# Imports after env setup
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langsmith import Client

# Initialize LangSmith client
client = Client()

# Load dataset
df = pd.read_csv("data/raw/listings.csv")
sample = df[["price", "number_of_reviews", "neighbourhood_group"]].dropna().head(20)

# -----------------------------
# CREATE LANGSMITH DATASET
# -----------------------------
dataset_name = f"airbnb_listings_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

try:
    dataset = client.create_dataset(
        dataset_name=dataset_name,
        description="Short-term rental listings data for AI analysis"
    )

    for _, row in sample.iterrows():
        client.create_example(
            dataset_id=dataset.id,
            inputs={
                "price": float(row["price"]),
                "number_of_reviews": int(row["number_of_reviews"]),
                "neighbourhood_group": str(row["neighbourhood_group"])
            },
            outputs={
                "insight_type": "pricing_or_demand"
            }
        )

    print(f"✓ Dataset creato: {dataset_name}")
    print(f"Dataset ID: {dataset.id}")

except Exception as e:
    print(f"Dataset già esistente o errore: {e}")

# -----------------------------
# ANALYSIS FUNCTION
# -----------------------------
def analyze_listings(inputs):
    """Analyze listing data and generate insights"""

    data_text = f"""
Price: {inputs['price']}
Number of Reviews: {inputs['number_of_reviews']}
Neighbourhood: {inputs['neighbourhood_group']}
"""

    prompt = f"""
You are a data analyst specialized in short-term rental markets.

Analyze this listing and generate 2-3 key business insights.

Focus on:
- pricing patterns
- demand signals
- neighbourhood characteristics

Listing:
{data_text}
"""

    llm = ChatOpenAI(model="gpt-4o-mini")
    response = llm.invoke([HumanMessage(content=prompt)])

    return {"insights": response.content}

# -----------------------------
# FIND DATASET (for reference)
# -----------------------------
try:
    datasets = list(client.list_datasets())
    dataset_obj = next((ds for ds in datasets if "airbnb_listings" in ds.name), None)

    if dataset_obj:
        print(f"✓ Dataset trovato: {dataset_obj.name}")
        print(f"Dataset ID: {dataset_obj.id}")
        print("→ Lancia experiment da LangSmith UI")

except Exception as e:
    print(f"Errore ricerca dataset: {e}")

# -----------------------------
# DIRECT TEST (LOCAL)
# -----------------------------
data_text = sample.to_string()

prompt = f"""
You are a data analyst specialized in short-term rental markets.

Analyze the dataset and generate 5 business insights.

Focus on:
- pricing patterns
- demand
- neighbourhood differences
- risks
- opportunities

Dataset:
{data_text}
"""

llm = ChatOpenAI(model="gpt-4o-mini")
response = llm.invoke([HumanMessage(content=prompt)])

print("\n" + "=" * 60)
print("ANALYSIS RESULTS:")
print("=" * 60)
print(response.content)