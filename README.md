# Venture Intelligence Engine

- Directory list just like 500 site: https://500.co/portfolio
- If the AI detects a difference between the database and the live web, a visual flag appears on the card (e.g., a yellow ⚠️ **Update Suggested** badge).
- **The "Show More" Toggle:** When they expand the card, they don't just see text. They see the structured `FinancialSignals`, the `CommercialMomentum`, the verified Founders, and the exact diff (e.g., `Old Stage: Seed` ➡️ `New Stage: Series A`).
- **The Action (Human-in-the-Loop):** The **"Accept Update"** button sits right there next to the source links. The VC reviews the AI's logic, clicks the button, and the directory heals itself.
- Button for downloading executive summary (PDF) with all the data in a specific same format for every single company.

## Purpose of project
This is a technical challenge for 500 Global, I need to polish my design decisions, scalability and quality arguments, and code structure to perfectly align with these requirements.


## Filters: 
**General:** It’s basically a system that performs three different filters, which is the Tier 1, Tier 2, and Tier 3. 

**Tier 1:** is basically something that detects changes. It works as a gatekeeper that checks for any change in the information on the website or maybe on the founders, LinkedIn, basically any type of change. Doesn’t matter if it’s minimum or not.
**Tier 2:** The Tier 2 is basically a chip AI model that works as a scraping agent that checks for those changes and checks if this is actually something important to verify with a deeper analysis. It’s basically the judge on deciding if we should throw a lot of investigation into it or if it’s something minimal and non-important.
**Tier 3:** Once the tier 2 decides if this is something important, when this is something important, it will just tell the tier 3 to review it and the tier 3 is basically an AI agent using a really powerful model that will scrape the website, will check for any changes in the whole web and we’ll make sure to have the lastest information updated.

**Rule:** If one company hasn’t had any triggered review on the last 30 days, we automatically trigger a tier three research into that company. So we do not miss anything. The worst case scenario would be having a one month old delay on the information.



## Stack
- FastAPI
- LangGraph


## How it works
  - 500 Global site https://500.co/portfolio = one-time seed to bootstrap the record
  - Tier 3 agent = the ongoing source of truth from that point forward
  - CompanyGoldenRecord = current best-known state, regardless of which source last updated it