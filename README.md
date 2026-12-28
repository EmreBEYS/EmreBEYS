<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&height=220&color=0:0f172a,45:312e81,100:7c3aed&text=Yunus%20Emre%20KUL&fontColor=ffffff&fontSize=42&fontAlignY=38&desc=Computer%20Engineering%20%E2%80%A2%20Systems%20Engineering%20%E2%80%A2%20Database%20Internals&descAlignY=58&descSize=15&animation=fadeIn"  alt="Yunus Emre KUL — Computer Engineering" />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&pause=1100&color=8B5CF6&center=true&vCenter=true&width=850&lines=Building+Database+Systems+from+Scratch;Database+Internals+%26+Systems+Engineering;Compiler+Design+%26+Backend+Development;Machine+Learning+%26+Geospatial+Analysis;Build+%E2%80%A2+Break+%E2%80%A2+Understand+%E2%80%A2+Improve"  alt="Engineering focus areas" />

<br/>

<a href="https://github.com/EmreBEYS">
  <img src="https://img.shields.io/badge/GitHub-EmreBEYS-181717?style=for-the-badge&logo=github&logoColor=white"  alt="GitHub" />
</a>
<a href="https://www.linkedin.com/in/yunus-emre-kul-8a75b82b6/">
  <img src="https://img.shields.io/badge/LinkedIn-Yunus%20Emre%20KUL-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"  alt="LinkedIn" />
</a>
<a href="https://emrebeys.github.io">
  <img src="https://img.shields.io/badge/Portfolio-Visit-7C3AED?style=for-the-badge&logo=githubpages&logoColor=white"  alt="Portfolio" />
</a>

</div>


## 01 // ENGINEERING PROFILE

Computer Engineering student at **İnönü University**, based in Malatya, Türkiye. I build systems from first principles to understand their architecture, correctness and engineering trade-offs.

My work spans **Database Internals**, **Systems Engineering**, **Compiler Engineering**, **Networking & Telecommunications**, and **Machine Learning**. YEKDB is my primary long-term engineering project.

## 02 // FLAGSHIP PROJECT

<a href="https://github.com/EmreBEYS/YEKDB"><picture><source media="(max-width: 600px)" srcset="assets/projects/yekdb-mobile.svg" /><img src="assets/projects/yekdb.svg" width="100%" alt="YEKDB: a relational database engine built from scratch in Java 21; V1 complete, V2 released as v2.0.0" /></picture></a>

**YEKDB** connects a SQL parser, B+ tree indexes and a page-oriented storage engine with transaction management and ACID-oriented reliability work. The v2.0.0 release includes physical WAL, crash recovery, checkpoints, an LRU buffer pool, cost-based query optimization and row-level concurrency control.

**MVCC is opt-in per database:** snapshot visibility and row-version chains are implemented; MVCC reads currently use visibility scans rather than historical B+ tree access.

**V2 is released:** authenticated TCP server, Java client and JDBC driver, persistent stored procedures, and physical backup/restore. Package smoke tests exercise client/server and JDBC access and verify a restored database. The server is intended for trusted local use; TLS and replication are not implemented. Published benchmarks also report higher SQL latency on small workloads compared with V1.

[Source code](https://github.com/EmreBEYS/YEKDB) · [Latest release: v2.0.0](https://github.com/EmreBEYS/YEKDB/releases/tag/v2.0.0) · [Release history](https://github.com/EmreBEYS/YEKDB/releases) · [Verification notes](docs/PROFILE_VERIFICATION.md)

## 03 // ACTIVE DEVELOPMENT

<div align="center">

<a href="https://github.com/EmreBEYS/YEKDB"><img src="assets/projects/yekdb-v2.svg" width="390" alt="YEKDB V2: v2.0.0 RELEASED / SPRINT 01-24" /></a>
<a href="https://github.com/EmreBEYS/YEKCompiler"><img src="assets/projects/yekcompiler.svg" width="390" alt="YEKCompiler: IN PROGRESS / SPRINT 00-07" /></a>
<a href="https://github.com/EmreBEYS/Telecom-Network-Simulation"><img src="assets/projects/telecom.svg" width="390" alt="Telecom Network Simulation: IN PROGRESS / 5 LABS DOCUMENTED" /></a>

</div>

**YEKCompiler:** a Rust implementation of a C17 subset front end. Lexer and expression parsing are available as libraries; executable compilation and code generation are future work.

**Telecom:** five documented Packet Tracer labs (00–04), covering LAN, inter-network routing, VLAN segmentation, inter-VLAN routing and static routing. Lab 04 records connectivity, traceroute and WAN failure/recovery checks; dynamic routing remains planned.

## 04 // RESEARCH & MACHINE LEARNING

<div align="center">

<a href="https://github.com/EmreBEYS/earthquake-building-damage-analysis"><img src="assets/projects/earthquake.svg" width="390" alt="Earthquake Damage Analysis: RESEARCH PROTOTYPE / V4" /></a>
<a href="https://github.com/EmreBEYS/uci-cleveland-heart-disease-ml"><img src="assets/projects/cleveland.svg" width="390" alt="Cleveland Heart Disease ML: CORE SCOPE COMPLETE" /></a>

</div>

**Earthquake research** combines Copernicus/OSM data, geospatial processing, building-damage mapping, temporal change analysis and spatial machine-learning validation in Malatya. The dashboard and reporting prototype are implemented; minority-class recovery remains weak, so the work reports model limitations alongside maps. Developed with **Fatih Şahin and Bilal Solmaz**.

**Cleveland ML** emphasizes leakage-aware preprocessing, nested cross-validation, calibration, SHAP and external-site evaluation. The core analysis and demo are implemented; the README still lists a demo screenshot and v1.0 tag as pending. Research and education use only.

## 05 // SELECTED ENGINEERING PROJECTS

<div align="center">

<a href="https://github.com/EmreBEYS/python-data-mining-exercises"><img src="assets/projects/data-mining.svg" width="390" alt="Python Data Mining Exercises: 13/13 SPRINTS IMPLEMENTED" /></a>
<a href="https://github.com/EmreBEYS/MOTAS-Smart-Dispatch-System"><img src="assets/projects/smart-dispatch.svg" width="390" alt="MOTAS Smart Dispatch: ACADEMIC / PERSONAL PROTOTYPE" /></a>
<a href="https://github.com/EmreBEYS/YOLO-Passenger-Counter"><img src="assets/projects/passenger-counter.svg" width="390" alt="YOLO Passenger Counter: ACADEMIC DEMO COMPLETE" /></a>
<a href="https://github.com/EmreBEYS/Java-Data-Structures-Visualizer"><img src="assets/projects/data-structures.svg" width="390" alt="Java Data Structures Visualizer: CORE SCOPE COMPLETE" /></a>
<a href="https://github.com/EmreBEYS/Public-Transport-Decision-Support-System"><img src="assets/projects/transport-dss.svg" width="390" alt="Public Transport DSS: SIMULATION PROTOTYPE COMPLETE" /></a>
<a href="https://github.com/oskayfrt/Kutuphane-Odunc-Iade-Sistemi"><img src="assets/projects/library.svg" width="390" alt="Library Management System: TEAM CONTRIBUTION" /></a>

</div>

The passenger counter measures detections per frame; unique-person tracking and reliable entry/exit counting are outside its current scope. The MOTAŞ prototype is a personal academic project, unaffiliated with the operator.

**Library Management System — four-person team:** my responsibilities cover application integration, custom queue/stack structures, search/sort algorithms and file storage. The linked public repository is an earlier team snapshot; it does not verify the latest local application or its release status.

<details>
<summary>More engineering practice</summary>

- [Digital Image Processing](https://github.com/EmreBEYS/digital-image-processing-python) — convolution, filtering, edge detection and numerical image-quality metrics.
- [NLP Text Classification](https://github.com/EmreBEYS/NLP-Text-Classification) — AG News, TF-IDF, document embeddings and classifier evaluation.
- [Android & Kotlin](https://github.com/EmreBEYS/android-kotlin-learning-projects) — 18 build-verified coursework applications, including Room and Compose.

</details>

## 06 // TECHNICAL TOOLKIT

<picture>
  <source media="(max-width: 600px)" srcset="assets/toolkit/engineering-stack-mobile.svg" />
  <img src="assets/toolkit/engineering-stack.svg" width="100%" alt="Languages: Java, Python, Rust, JavaScript, C++. Databases: YEKDB, PostgreSQL, SQLAlchemy. Backend: Flask. Systems: WAL, MVCC, recovery. Networks: Cisco IOS, IPv4, VLAN. Data: GeoPandas, scikit-learn, SHAP, YOLO. Tools: Git, Actions, Maven, Cargo, JUnit. OS: Windows, macOS, Linux." />
</picture>

## 07 // ENGINEERING ROADMAP

A direction for **2026–2027**, not a set of release-date commitments.

| Project | Status | Current boundary / next direction |
| --- | --- | --- |
| YEKDB V1 | Completed | Relational engine baseline through Sprint 00-40 |
| YEKDB V2 | Released (v2.0.0) | Sprint 01-24; TCP server, JDBC, backup/restore, and release automation |
| YEKDB V3 | Planned | Advanced database architecture; no completion claimed |
| Distributed YEKDB | Planned | Distributed storage, replication and consensus research |
| YEKCompiler | In Progress | Sprint 00-07 expression parser; remaining compilation pipeline planned |
| Telecom Network Simulation | In Progress | Five documented labs; dynamic routing and services next |

## 08 // GITHUB ACTIVITY

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/profile-overview-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/profile-overview.svg" width="100%" alt="GitHub profile overview: public contribution calendar" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/github-statistics-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/github-statistics.svg" width="390" alt="GitHub statistics: public contributions and repository counts" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/most-used-languages-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/most-used-languages.svg" width="390" alt="Most used languages by bytes in owned public repositories" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/contribution-activity-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/contribution-activity.svg" width="100%" alt="Weekly contribution activity" />
</picture>

<details>
<summary>Contribution Snake & Pac-Man</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/github-contribution-grid-snake.svg" width="100%" alt="Contribution Snake" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/pacman-contribution-graph-dark.svg" />
  <img src="https://raw.githubusercontent.com/EmreBEYS/EmreBEYS/output/pacman-contribution-graph.svg" width="100%" alt="Pac-Man Contribution Animation" />
</picture>

</details>

</div>

<sub>Generated from GitHub API data. Language share measures repository bytes, not proficiency. Public activity and animations refresh daily; last successful assets remain available if a refresh fails.</sub>

## 09 // CONNECT

<div align="center">

<a href="https://www.linkedin.com/in/yunus-emre-kul-8a75b82b6/">
<img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://github.com/EmreBEYS">
<img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</a>
<a href="https://emrebeys.github.io">
<img src="https://img.shields.io/badge/Portfolio-Visit-7C3AED?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" />
</a>

<br/><br/>

![Profile Views](https://komarev.com/ghpvc/?username=EmreBEYS&color=7C3AED&style=flat-square)

### Build • Break • Understand • Improve

*Engineering is not just about using technology.*
*It is about understanding how technology works.*

</div>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&height=110&section=footer&color=0:7c3aed,50:312e81,100:0f172a" alt="Midnight Purple footer" />
