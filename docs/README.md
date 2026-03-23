# Berlin Airbnb Market Analysis

This project analyzes Airbnb listings in Berlin to understand pricing patterns and demand dynamics.

## Dashboard Overview

An interactive Tableau dashboard was created to:

* Analyze average price across neighbourhoods
* Explore the relationship between price and number of reviews
* Identify key market trends and outliers

## Key Insights

* Central areas such as Mitte have significantly higher average prices
* Higher prices tend to be associated with fewer reviews, suggesting lower demand
* Most listings are concentrated in lower price ranges

## Autonomous Agent Design

The system is designed as a simple analytical agent that processes Airbnb listing data and generates insights.

* **Input:** Airbnb listings dataset (price, reviews, neighbourhood)
* **Processing:** Data visualization and analysis using Tableau
* **Logic:** Identification of key metrics such as average price and listing distribution
* **Output:** Interactive dashboard and business insights
* **Future Extension:** The agent can be extended to automatically update data and generate periodic repor


## AI-Generated Insights

The AI agent was used to analyze Airbnb listing data and generate business insights.

### Example Insights:

- High competition in popular areas like Mitte and Pankow may lead to price pressure and reduced profitability.
- Listings relying on a small number of high reviews are at risk if ratings decline.
- Lower-visibility listings with competitive pricing present marketing opportunities.
- High-review neighbourhoods offer potential for premium pricing strategies.

These insights demonstrate how AI can support decision-making in pricing, investment, and marketing strategies.

## AI Implementation

The insights above were generated using an AI agent built with OpenAI API.

The agent processes structured Airbnb data and produces actionable business insights automatically.

This demonstrates how AI can replace manual analysis and provide continuous intelligence.

## Automation with n8n

The AI agent can be integrated into an n8n workflow to automate decision-making.

Example workflow:
1. Data is analyzed by the AI agent
2. Insights are generated
3. n8n triggers actions such as:
   - Notifications
   - Reports
   - Task creation

This enables scalable and automated business processes.

The AI agent was tested on a sample dataset to simulate real-time monitoring scenarios.

## Project Summary

This project demonstrates an end-to-end AI workflow:
- Data input via webhook
- AI-driven insight generation
- Monitoring with LangSmith
- Structured dataset for future BI integration

## Future Improvements

- Tableau dashboard integration
- Automated data storage
- Advanced analytics and forecasting

## Documentation
All project documentation is available in the /docs folder.

## Outputs
Generated insights are stored in /outputs.

## Evaluation
See /docs/evaluation.md for evaluation methodology and results.

## Dashboard
See /docs/dashboard_explanation.md for dashboard details.

## Architecture Overview

- Data: Airbnb dataset (CSV)
- Processing: Python script (agent.py)
- AI Layer: OpenAI API
- Orchestration: n8n workflow
- Monitoring: LangSmith
- Visualization: Tableau dashboard

## LangSmith Monitoring & Evaluation

This project uses LangSmith to monitor and evaluate AI-generated insights.

- Dataset: https://smith.langchain.com/o/b026d9fe-3e3c-412f-8dc9-1b471dbfe036/datasets/c385a73e-8488-43e9-8765-690bb61ef933
- Experiment Results: https://smith.langchain.com/o/b026d9fe-3e3c-412f-8dc9-1b471dbfe036/datasets/c385a73e-8488-43e9-8765-690bb61ef933

Note: The dataset includes executed experiment runs and evaluation outputs.