<div align="center">

<img src="./terminal.svg" width="100%" alt="Dhruv Jain — Data Intern at Digii Campus. Open to full-time Data Analyst roles." />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=16&duration=3000&pause=1400&color=E3B341&center=true&vCenter=true&width=720&lines=I+check+my+own+numbers+before+anyone+else+has+to.;SQL+%E2%86%92+dashboards+%E2%86%92+decisions.;Data+Intern+%40+Digii+Campus+%C2%B7+open+to+Data+Analyst+roles." alt="I check my own numbers before anyone else has to." />

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-jaindhruv1923-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jaindhruv1923)
[![Portfolio](https://img.shields.io/badge/Portfolio-live_site-E3B341?style=for-the-badge&logo=googlechrome&logoColor=black)](https://jaindhruv1923.github.io/initial_portfolio_wesbite/)
[![Email](https://img.shields.io/badge/Email-say_hello-30363D?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jaindhruv1923@gmail.com)

</div>

<br/>

<img src="./sections/01.svg" width="100%" alt="01 about" />

<table>
<tr>
<td width="58%" valign="top">

I'm a **Data Intern at Digii Campus** (formerly CollPoll), a higher-education SaaS platform that runs admissions, academics, attendance, exams and campus operations for colleges across India. My job is the layer between the database and the people who make decisions: I write SQL against **live, multi-tenant production databases** and turn it into the reports and dashboards that college admins open every day.

Outside work I build end-to-end analytics projects. I scrape or generate the data, clean it, model it, and ship it as something a non-technical person can actually use, from a Power BI report to a Chrome extension that runs on a job board.

Final-year **B.Tech CSE (AI & Data Science)** at BML Munjal University, graduating 2027.

</td>
<td width="42%" valign="top">

```yaml
role:      Data Intern @ Digii Campus
based:     Bengaluru, India
studying:  B.Tech CSE (AI & DS) · '27
strongest: SQL · Power BI · Python
learning:  query tuning · BI modelling
           data stack (Trino, Superset)
looking:   full-time Data Analyst roles
ask me:    why UNION ALL beat a JOIN
```

</td>
</tr>
</table>

<br/>

<img src="./sections/02.svg" width="100%" alt="02 at digii campus" />

**The setup.** Every college on the platform is its own tenant, so each query has to run against the right college's data and nobody else's. Light, live reports read the production database directly; heavier analysis runs on a separate analytics warehouse.

**What I've shipped and worked on**

- **Weekly movement report on a live database.** Wrote the SQL for a per-student weekly summary of campus gate activity in **Apache Superset**. Conditional aggregation (`CASE WHEN` + `GROUP BY`) turns a raw row-per-punch log into one clean row per student per week, with entry, exit and exception counts. Totals are reconciled against the source before anything ships, then the query is published as a reusable dataset and chart.
- **Consumable Assets dashboard.** Designed a 4-tab dashboard (summary, reorder, spend & expiry, usage) in **Zoho Analytics** on Trino data. Three source tables are stacked with `UNION ALL` instead of joined, so one item's purchases and handovers can never multiply each other. Aggregate formulas give usage %, expired-spend % and reorder quantity, and three dashboard-wide filters drive every tab.
- **Data quality, not just charts.** Validation surfaced duplicate handover rows, items with no reorder level, and legacy KPI cards reporting **191% utilisation**. Each one was written up and flagged to the product team instead of being hidden in a chart.
- **Dashboard rollouts.** Mapping which datasets each dashboard depends on, module by module, so analytics can be switched on for new client institutions.

<br/>

<img src="./sections/03.svg" width="100%" alt="03 daily log" />

<sub>What I worked on recently, updated from the command line after work. Client details stay private.</sub>

<!--LOG:START-->
| day | what I worked on |
|:--|:--|
| `2026-12-10` Thu | Walked my team through the Consumable Assets dashboard and the SQL behind it |
| `2026-12-09` Wed | Mapped dashboards to their source datasets by module for a new client rollout |
| `2026-12-08` Tue | Built the Consumable Assets dashboard in Zoho Analytics: 4 tabs, one UNION ALL query table |
| `2026-12-07` Mon | Explored the asset tables on Trino and designed the dashboard layout and formulas |
<!--LOG:END-->

<br/>

<img src="./sections/04.svg" width="100%" alt="04 featured projects" />

### Profitara · retail BI & customer analytics

<p align="center">
  <img src="./assets/projects/profitara/06_rfm_scatter.png" height="176" alt="Profitara RFM segmentation" />
  <img src="./assets/projects/profitara/04_churn_distribution.png" height="176" alt="Profitara churn risk distribution" />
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
  <img src="./assets/projects/naukri-saaf/01_macro_risk_overview.png" height="172" alt="Naukri Saaf risk overview dashboard" />
  <img src="./assets/projects/naukri-saaf/03_extension_live_on_indeed.png" height="172" alt="Naukri Saaf Chrome extension running on Indeed" />
</p>

> **Question:** how many job ads are never meant to be filled, and can a job seeker spot them before applying?

- Scraped and cleaned **2,851 real listings** from LinkedIn, Indeed and Glassdoor; **29.3%** show strong signs of being ghost postings.
- No public "ghost job" label exists, so I built one: **14 weak-supervision labelling rules** (Cohen's κ = 0.589) over **73 engineered features** such as repost frequency, vagueness and salary transparency.
- Every prediction is explained with **SHAP**, and a privacy-first **Chrome extension** scores listings live on Indeed without sending browsing data anywhere.

[![Repo](https://img.shields.io/badge/code-repository-181717?style=flat-square&logo=github)](https://github.com/jaindhruv1923/Project-Naukri-Saaf-Job-Listings-Analysis)
[![Live](https://img.shields.io/badge/live-Streamlit_dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://project-naukri-saaf-job-listings-analysis-n5wk7z29paqpjajni2q7.streamlit.app/)
![Stack](https://img.shields.io/badge/Python_·_LightGBM_·_SHAP_·_Power_BI_·_Chrome_MV3-30363D?style=flat-square)

<br/>

### KAVACH · security-governed agentic AI DevOps

<p align="center">
  <img src="./assets/projects/kavach/figure1_architecture.png" height="166" alt="KAVACH architecture" />
  <img src="./assets/projects/kavach/02_CI_Security_Gate_PASS.png" height="166" alt="KAVACH CI security gate passing" />
</p>

> **Question:** if an AI agent writes code, what stops it leaking secrets or quietly breaking something three files away?

- A **deterministic security gate** runs before any agent output is accepted: a PII and credential scanner (**F1 = 1.00**) and prompt-injection checks.
- An **AST call-graph analyser** shows the blast radius of a change: which functions call the code being modified.
- **164/164 pytest tests** passing in a GitHub Actions CI gate.

[![Repo](https://img.shields.io/badge/code-repository-181717?style=flat-square&logo=github)](https://github.com/jaindhruv1923/KAVACH)
![Stack](https://img.shields.io/badge/Python_·_FastAPI_·_Qdrant_·_Gemini_·_pytest-30363D?style=flat-square)

<br/>

<details>
<summary><b>More projects: Archon Copilot · Grilli</b></summary>
<br/>

**Archon Copilot · AI IDE with hybrid RAG.** BM25 keyword search plus dense embeddings plus a cross-encoder reranker, benchmarked on **78 question-answer pairs** with a local LLM judge. Next.js · FastAPI · ChromaDB · Ollama.
[Repository →](https://github.com/jaindhruv1923/ARCHON)

**Grilli · full-stack restaurant reservations.** Turned a static template into a working booking system: 6 template bugs fixed, a 5-endpoint REST API with double-booking protection, and MongoDB Atlas persistence. Node.js · Express · MongoDB.
[Repository →](https://github.com/jaindhruv1923/grilli-fullstack-restaurant-reservation-system)

</details>

<br/>

<img src="./sections/05.svg" width="100%" alt="05 changelog" />

<sub>I treat myself like software: small releases, shipped often, nothing marked stable for long.</sub>

```diff
@@ v0.1 · 2023 @@  boot
+ started B.Tech CSE (AI & Data Science) at BML Munjal University
+ first lines of Python, first SELECT * FROM

@@ v0.4 · 2025 – early 2026 @@  widening the surface
+ design side: Figma components, customer personas, storyboarding
+ security side: IoT interface & data security (CertNexus)

@@ v0.7 · Jun – Oct 2026 @@  the build sprint
+ Microsoft Power BI track: ETL, data modelling, DAX, report design
+ shipped Profitara, Naukri Saaf and KAVACH end to end
+ Research & Strategy Intern, Udaghosh Social Welfare Society
- removed: tutorial numbers in my own READMEs. if a notebook didn't compute it, it's gone

@@ v0.9 · Oct 2026 → now @@  production
+ Data Intern at Digii Campus: live multi-tenant SQL, Superset, Zoho Analytics, Trino
+ learned the hard way: stack with UNION ALL, join only one-row-per-key data
+ reconcile every total against the source before anyone else sees it

@@ v1.0 · next @@  compiling…
+ full-time Data Analyst role
+ deeper statistics: experiment design, causal thinking
+ faster SQL on big tables: query plans, indexing, partitioning
```

<sub><code>$ git log --oneline me | wc -l  →  still counting</code></sub>

<br/>

<img src="./sections/06.svg" width="100%" alt="06 toolkit" />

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

<img src="./sections/07.svg" width="100%" alt="07 timeline" />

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

<img src="./sections/08.svg" width="100%" alt="08 activity" />

<div align="center">

<img src="https://raw.githubusercontent.com/jaindhruv1923/jaindhruv1923/output/contrib.svg" width="100%" alt="Contribution graph for the last year" />

<br/><br/>

<sub><code>$ echo "thanks for stopping by — say hi on LinkedIn"</code></sub>

</div>
