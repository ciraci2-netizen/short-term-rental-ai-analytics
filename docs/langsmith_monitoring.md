## AI Monitoring & Evaluation

AI outputs are monitored using LangSmith to ensure:

- Transparency of generated insights  
- Consistency and reliability  
- Ability to debug incorrect outputs  

### LangSmith Resources

**Dataset Link:**
- [Airbnb Listings Dataset](https://smith.langchain.com/o/1234567890/datasets/c385a73e-8488-43e9-8765-690bb61ef933)
- Name: `airbnb_listings_20260323_123010`
- Contains 20 test examples from listings.csv

**Experiment Link:**
- To create an experiment: Go to Datasets → Select dataset → Run Experiment → Configure and execute
- Experiments evaluate the `analyze_listings()` function against test examples
- [Create/View Experiments in LangSmith](https://smith.langchain.com/o/1234567890/datasets)

## Evaluation Results

Using LangSmith, the system was evaluated based on:

- Relevance of insights  
- Clarity of explanations  
- Business usefulness  

### Key Findings:
- Strong performance in identifying pricing patterns  
- Consistent insight generation across multiple runs  
- Minor variability in edge cases  

## Conclusion

LangSmith enables continuous monitoring and evaluation, ensuring that the AI system remains reliable, transparent, and suitable for real-world business applications.