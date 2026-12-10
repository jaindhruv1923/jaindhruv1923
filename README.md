<div align="center">

<img src="./terminal.svg" width="100%" alt="Dhruv Jain — Data Intern at Digii Campus. Open to full-time Data Analyst roles." />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=16&duration=3000&pause=1400&color=E3B341&center=true&vCenter=true&width=720&lines=I+check+my+own+numbers+before+anyone+else+has+to.;SQL+%E2%86%92+dashboards+%E2%86%92+decisions.;Data+Intern+%40+Digii+Campus+%C2%B7+open+to+Data+Analyst+roles." alt="I check my own numbers before anyone else has to." />

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-jaindhruv1923-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jaindhruv1923)
[![Portfolio](https://img.shields.io/badge/Portfolio-live_site-E3B341?style=for-the-badge&logo=googlechrome&logoColor=black)](https://jaindhruv1923.github.io/initial_portfolio_wesbite/)
[![Email](https://img.shields.io/badge/Email-say_hello-30363D?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jaindhruv1923@gmail.com)

</div>

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  01 ▸ about                                                              │
╰──────────────────────────────────────────────────────────────────────────╯
```

<table>
<tr>
<td width="58%" valign="top">

I'm a **Data Intern at Digii Campus** (formerly CollPoll), a higher-education SaaS platform used by colleges across India. I write SQL against **live, multi-tenant production databases** and turn it into the reports and dashboards that college admins open every day.

Outside work I build end-to-end analytics projects: scrape or generate the data, clean it, model it, and ship it as something a non-technical person can use, from Power BI reports to a Chrome extension.

Final-year **B.Tech CSE (AI & Data Science)** at BML Munjal University, graduating 2027.

</td>
<td width="42%" valign="top">

```yaml
role:      Data Intern @ Digii Campus
based:     Bengaluru, India
studying:  B.Tech CSE (AI & DS) · '27
strongest: SQL · Power BI · Python
learning:  query tuning · BI modelling
looking:   full-time Data Analyst roles
```

</td>
</tr>
</table>

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  02 ▸ at digii campus                                                    │
╰──────────────────────────────────────────────────────────────────────────╯
```

- **Weekly movement report, live database.** Wrote the SQL for a per-student weekly summary of campus gate activity in **Apache Superset**, running on a live multi-tenant MySQL database. Conditional aggregation turns a raw row-per-punch log into one clean row per student per week, and the totals are reconciled against the source before it ships.
- **Consumable Assets dashboard.** Designed a 4-tab dashboard in **Zoho Analytics** on Trino data. Three source tables are stacked with `UNION ALL` instead of joined, so purchases and handovers are never double-counted, with KPIs for usage %, expired spend and reorder quantity.
- **Data quality, not just charts.** Validation surfaced duplicate records, items with no reorder level and legacy KPI cards reporting **191% utilisation**, all flagged back to the product team.
- **Rollouts.** Mapping which datasets each dashboard depends on, so analytics can be switched on for new client institutions.

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  03 ▸ featured projects                                                  │
╰──────────────────────────────────────────────────────────────────────────╯
```

### Profitara · retail BI & customer analytics

<p align="center">
  <img src="./assets/projects/profitara/02_health_scorecard.png" width="49%" alt="Profitara executive health scorecard" />
  <img src="./assets/projects/profitara/06_rfm_scatter.png" width="49%" alt="Profitara RFM segmentation" />
</p>

> **Question:** in a thin-margin retail business, which customers are worth protecting, and which discounts are burning money?

- End-to-end pipeline on **10,000 transactions**: Python and DuckDB for ETL, 42 analytical SQL queries, a Power BI star schema and a 13-page Streamlit app.
- **Churn classifier (AUC 0.91)** flags **361 high-value customers at risk**; a **Random Forest CLV model (R² 0.930)** ranks who matters most.
- **RFM segmentation** and **52 Apriori cross-sell rules** turn the models into actions a store team can take.

[![Repo](https://img.shields.io/badge/code-repository-181717?style=flat-square&logo=github)](https://github.com/jaindhruv1923/Project-Profitara-Retail-BI-Pipeline)
[![Live](https://img.shields.io/badge/live-Streamlit_app-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://project-profitara-retail-bi-pipeline-kgg8tjm3e9umxkbhd86r3j.streamlit.app/)
![Stack](https://img.shields.io/badge/Python_·_SQL_·_DuckDB_·_Power_BI_·_scikit--learn-30363D?style=flat-square)

<br/>

### Naukri Saaf · ghost job detection

<p align="center">
  <img src="./assets/projects/naukri-saaf/01_macro_risk_overview.png" width="49%" alt="Naukri Saaf risk overview dashboard" />
  <img src="./assets/projects/naukri-saaf/03_extension_live_on_indeed.png" width="49%" alt="Naukri Saaf Chrome extension running on Indeed" />
</p>

> **Question:** how many job ads are never meant to be filled, and can a job seeker spot them before applying?

- Scraped and cleaned **2,851 real listings** from LinkedIn, Indeed and Glassdoor; **29.3%** show strong signs of being ghost postings.
- No public "ghost job" label exists, so I built one: **14 weak-supervision labelling rules** (Cohen's κ = 0.589) over **73 engineered features** such as repost frequency, vagueness and salary transparency.
- Every prediction is explained with **SHAP**, and a privacy-first **Chrome extension** scores listings live on Indeed without sending browsing data anywhere.

[![Repo](https://img.shields.io/badge/code-repository-181717?style=flat-square&logo=github)](https://github.com/jaindhruv1923/Project-Naukri-Saaf-Job-Listings-Analysis)
[![Live](https://img.shields.io/badge/live-Streamlit_dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://project-naukri-saaf-job-listings-analysis-n5wk7z29paqpjajni2q7.streamlit.app/)
![Stack](https://img.shields.io/badge/Python_·_LightGBM_·_SHAP_·_Power_BI_·_Chrome_MV3-30363D?style=flat-square)

<br/>

<details>
<summary><b>More projects: KAVACH · Archon Copilot · Grilli</b></summary>
<br/>

**KAVACH · security-governed agentic AI DevOps.** A deterministic security gate that runs before any AI agent's code is accepted: a PII scanner (F1 = 1.00), an AST call-graph analyser that shows the blast radius of a change, and **164/164 passing pytest tests** in CI. Python · FastAPI · Qdrant · Gemini · Ollama.
[Repository →](https://github.com/jaindhruv1923/KAVACH)

**Archon Copilot · AI IDE with hybrid RAG.** BM25 keyword search plus dense embeddings plus a cross-encoder reranker, benchmarked on **78 question-answer pairs** with a local LLM judge. Next.js · FastAPI · ChromaDB · Ollama.
[Repository →](https://github.com/jaindhruv1923/ARCHON)

**Grilli · full-stack restaurant reservations.** Turned a static template into a working booking system: 6 template bugs fixed, a 5-endpoint REST API with double-booking protection, and MongoDB Atlas persistence. Node.js · Express · MongoDB.
[Repository →](https://github.com/jaindhruv1923/grilli-fullstack-restaurant-reservation-system)

</details>

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  04 ▸ toolkit                                                            │
╰──────────────────────────────────────────────────────────────────────────╯
```

<div align="center">

<img src="https://skillicons.dev/icons?i=python,mysql,postgres,mongodb,git,github,githubactions,fastapi,nodejs,vscode&theme=dark&perline=10" alt="Python, MySQL, PostgreSQL, MongoDB, Git, GitHub, GitHub Actions, FastAPI, Node.js, VS Code" />

<br/><br/>

![SQL](https://img.shields.io/badge/SQL-joins_·_CTEs_·_window_functions-30363D?style=flat-square)
![Trino](https://img.shields.io/badge/Trino-DD00A1?style=flat-square&logo=trino&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat-square&logo=duckdb&logoColor=black)
![Superset](https://img.shields.io/badge/Apache_Superset-20A6C9?style=flat-square&logo=apachesuperset&logoColor=white)
![Zoho Analytics](https://img.shields.io/badge/Zoho_Analytics-E42527?style=flat-square&logo=zoho&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logoColor=black)
![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  05 ▸ timeline                                                           │
╰──────────────────────────────────────────────────────────────────────────╯
```

```text
2026 Oct ─●─ now    Data Intern                     Digii Campus (formerly CollPoll) · Bengaluru
          │         SQL on live multi-tenant DBs · Superset reports · Zoho Analytics dashboards
          │
2026 Jul ─●─ Oct    Research & Strategy Intern      Udaghosh Social Welfare Society · Remote
          │         Higher-education research · comparative analysis · strategy reports
          │
2023     ─●─ 2027   B.Tech CSE (AI & Data Science)  BML Munjal University · Gurugram
```

<details>
<summary><b>Certifications (Microsoft, 2026)</b></summary>
<br/>

- [Harnessing the Power of Data with Power BI](./assets/certs/powerbi_harnessing-1.png)
- [Extract, Transform and Load Data in Power BI](./assets/certs/powerbi_etl-1.png)
- [Data Modeling in Power BI](./assets/certs/powerbi_data_modeling-1.png)
- [Creative Designing in Power BI](./assets/certs/powerbi_creative_design-1.png)
- [Preparing Data for Analysis with Microsoft Excel](./assets/certs/excel_data_prep-1.png)

</details>

<br/>

```
╭──────────────────────────────────────────────────────────────────────────╮
│  06 ▸ activity                                                           │
╰──────────────────────────────────────────────────────────────────────────╯
```

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jaindhruv1923/jaindhruv1923/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/jaindhruv1923/jaindhruv1923/output/github-contribution-grid-snake.svg" alt="Contribution graph being eaten by a snake" />
</picture>

<br/><br/>

<sub><code>$ echo "thanks for stopping by — say hi on LinkedIn"</code></sub>

</div>
