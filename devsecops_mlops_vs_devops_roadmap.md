# DevOps vs DevSecOps vs MLOps — Skills & Tools Roadmap

> A side-by-side roadmap comparing the three disciplines, their overlapping foundations, and where they diverge. DevOps is the baseline; DevSecOps layers security onto it; MLOps layers machine-learning lifecycle concerns onto it.

---

## 1. DevOps at a Glance (The Baseline)

DevOps unifies development and operations through automation, CI/CD, observability, and cultural collaboration. Every other discipline in this document inherits from it.

### Core Pillars
- **Culture** — collaboration between devs, ops, QA, security
- **Automation** — CI/CD pipelines, IaC, configuration management
- **Measurement** — DORA metrics, SLOs/SLIs, observability
- **Sharing** — feedback loops, blameless post-mortems

### DevOps Skills Tree

```
DevOps
├── Linux & Networking Fundamentals
├── Programming/Scripting (Python, Bash, Go)
├── Version Control (Git, branching strategies)
├── CI/CD (Jenkins, GitHub Actions, GitLab CI, CircleCI)
├── Containers & Orchestration (Docker, Kubernetes, Helm)
├── IaC (Terraform, Pulumi, Ansible, CloudFormation)
├── Cloud Platforms (AWS, Azure, GCP)
├── Observability (Prometheus, Grafana, ELK, OpenTelemetry)
├── Configuration Management (Ansible, Chef, Puppet)
├── Artifact/Image Registries (Harbor, Artifactory, ECR)
├── Release Strategies (Blue/Green, Canary, Rolling)
└── SRE Practices (SLOs, Error Budgets, Incident Response)
```

### DevOps Tools (Quick Reference)

| Layer | Tools |
|---|---|
| Source Control | Git, GitHub, GitLab, Bitbucket |
| CI/CD | Jenkins, GitHub Actions, GitLab CI, Argo CD, Tekton |
| Containers | Docker, Podman, Buildah |
| Orchestration | Kubernetes, OpenShift, Nomad, ECS/EKS/AKS/GKE |
| IaC | Terraform, Pulumi, Ansible, CloudFormation |
| Observability | Prometheus, Grafana, Loki, Tempo, Datadog, ELK |
| Cloud | AWS, Azure, GCP |
| Secrets | HashiCorp Vault, AWS Secrets Manager, SOPS |

---

## 2. DevSecOps Roadmap (DevOps + Security)

DevSecOps bakes security into every phase of the SDLC ("shift-left security") instead of treating it as a final gate. It inherits the entire DevOps tree and adds a security layer.

### 2.1 Why DevSecOps?
- Vulnerabilities found in production cost **30x more** than in design.
- Compliance (SOC2, ISO 27001, PCI-DSS, HIPAA, GDPR) demands auditable controls.
- Cloud-native attacks (supply-chain, misconfig, container escapes) require automation.

### 2.2 DevSecOps Skills Tree (Δ over DevOps)

```
DevSecOps
├── All of DevOps
└── Security Layer
    ├── Security Fundamentals
    │   ├── CIA triad, STRIDE, OWASP Top 10
    │   ├── Threat Modeling (PASTA, MITRE ATT&CK)
    │   ├── Cryptography basics (TLS, hashing, PKI)
    │   └── Zero Trust Architecture
    ├── Secure SDLC
    │   ├── SAST (Static Analysis)
    │   ├── DAST (Dynamic Analysis)
    │   ├── SCA (Software Composition Analysis)
    │   ├── IAST & RASP
    │   └── Secret Scanning
    ├── Container & Cloud Security
    │   ├── Image Scanning (Trivy, Grype, Snyk)
    │   ├── Runtime Security (Falco, Tetragon, Aqua)
    │   ├── CSPM (Wiz, Prisma Cloud, Defender)
    │   ├── Pod Security Standards, OPA/Gatekeeper, Kyverno
    │   └── SBOM & SLSA Provenance
    ├── Identity & Access
    │   ├── SSO/SAML/OIDC, RBAC/ABAC
    │   ├── Secrets Management (Vault)
    │   ├── Service Identity (SPIFFE/SPIRE, mTLS)
    │   └── Least Privilege, JIT access
    ├── Infrastructure Security
    │   ├── Network Policies, WAF, DDoS protection
    │   ├── Patch & Vulnerability Mgmt
    │   └── Hardening (CIS Benchmarks, STIG)
    ├── Supply Chain Security
    │   ├── SBOM (CycloneDX, SPDX)
    │   ├── Sigstore, Cosign, in-toto
    │   └── Dependency Pinning, Reproducible Builds
    ├── Compliance as Code
    │   ├── OPA/Rego, Sentinel, Cedar
    │   └── Audit Pipelines (auditree, compliance-trestle)
    └── Incident Response
        ├── Forensics, IR playbooks
        └── Detection Engineering (Sigma rules, SIEM/SOAR)
```

### 2.3 DevSecOps Tools (Quick Reference)

| Phase | Tools |
|---|---|
| Pre-commit / IDE | git-secrets, Talisman, Snyk Code, Semgrep |
| SAST | SonarQube, Checkmarx, Semgrep, CodeQL |
| DAST | OWASP ZAP, Burp Suite, StackHawk, Nuclei |
| SCA | Snyk, Dependabot, OWASP Dependency-Check, Renovate |
| Secrets | Gitleaks, TruffleHog, detect-secrets |
| Container Image | Trivy, Grype, Clair, Docker Scout, Snyk Container |
| Runtime | Falco, Tetragon, Aqua, Sysdig Secure |
| Cloud/CSPM | Wiz, Prisma Cloud, Lacework, AWS GuardDuty |
| Policy as Code | OPA/Gatekeeper, Kyverno, Conftest, Sentinel |
| Supply Chain | Sigstore/Cosign, SLSA framework, in-toto, Witness |
| Secrets Mgmt | HashiCorp Vault, AWS Secrets Manager, Sealed Secrets |
| Compliance | auditree, Inspec, compliance-trestle, Drata, Vanta |
| SIEM/SOAR | Splunk, Elastic Security, Chronicle, Panther, Tines |

### 2.4 DevSecOps Pipeline (Where Each Tool Fits)

```
Code ─▶ [SAST · Secrets · Pre-commit] ─▶ Build ─▶ [SCA · SBOM Gen · Image Scan] ─▶
Package ─▶ [Sign (Cosign) · Sign attestations] ─▶ Deploy ─▶ [Policy Gate (OPA) · Admission] ─▶
Runtime ─▶ [Falco · CSPM · SIEM] ─▶ Feedback ─▶ [IR · Forensics · Lessons learned]
```

### 2.5 Learning Path (Suggested Order)
1. Linux, networking, and Git (DevOps foundation)
2. One cloud (AWS or Azure) to associate-cert level
3. Containers → Kubernetes (CKA)
4. CI/CD (GitHub Actions or GitLab CI)
5. IaC (Terraform Associate)
6. Security basics: OWASP Top 10, CIA triad, threat modeling
7. SAST + SCA + Secrets in your CI pipeline
8. Container + IaC scanning (Trivy, Checkov)
9. Policy as Code (OPA/Kyverno)
10. Runtime detection (Falco) + cloud posture (CSPM)
11. Supply chain: SBOM, Sigstore, SLSA L3
12. Compliance as Code + audit pipelines
13. IR drills and purple-team exercises

---

## 3. MLOps Roadmap (DevOps + Machine Learning Lifecycle)

MLOps applies DevOps principles to the ML lifecycle — data, training, deployment, monitoring, and governance of models. Models are not stateless services; they have data dependencies, drift, and retraining loops.

### 3.1 Why MLOps?
- Most ML projects never reach production ("pilot purgatory").
- Models degrade silently (data/concept drift) — must be monitored.
- Reproducibility, lineage, and governance are regulatory requirements.
- Retraining + feature stores + online inference require new automation.

### 3.2 MLOps Skills Tree (Δ over DevOps)

```
MLOps
├── All of DevOps
└── ML Lifecycle Layer
    ├── Data Engineering
    │   ├── SQL, Data Modeling (Star/Snowflake)
    │   ├── ETL/ELT (Airflow, Dagster, Prefect)
    │   ├── Data Lakes / Lakehouses (Delta, Iceberg, Hudi)
    │   ├── Data Quality (Great Expectations, Soda, Deequ)
    │   └── Streaming (Kafka, Pulsar, Flink, Spark Streaming)
    ├── ML Fundamentals
    │   ├── Statistics, Probability, Linear Algebra basics
    │   ├── Classical ML (scikit-learn, XGBoost, LightGBM)
    │   ├── Deep Learning (PyTorch, TensorFlow, JAX)
    │   ├── NLP / CV / RecSys (as domain dictates)
    │   └── Evaluation: metrics, bias/fairness, error analysis
    ├── Experiment & Model Management
    │   ├── Experiment Tracking (MLflow, W&B, Neptune, ClearML)
    │   ├── Model Registry & Versioning
    │   ├── Hyperparameter Tuning (Optuna, Ray Tune, Hyperopt)
    │   └── Reproducibility (DVC, lakeFS, Pachyderm)
    ├── Feature Engineering
    │   ├── Feature Stores (Feast, Tecton, Vertex Feature Store)
    │   ├── Online vs Offline features
    │   └── Point-in-time correctness
    ├── Training Infrastructure
    │   ├── Distributed Training (Ray, Horovod, DeepSpeed, FSDP)
    │   ├── GPU Orchestration (K8s + NVIDIA device plugin, Run:AI)
    │   ├── Spot/Preemptible strategies
    │   └── Cost-aware scheduling
    ├── Model Deployment
    │   ├── Online inference (REST/gRPC, Triton, vLLM, TFServing)
    │   ├── Batch inference (Spark, Ray, BigQuery ML)
    │   ├── Streaming inference (Kafka + model server)
    │   ├── Edge / On-device (TFLite, ONNX, CoreML)
    │   ├── Shadow / Canary / A/B testing of models
    │   └── Model Serving Frameworks (BentoML, KServe, Seldon)
    ├── Monitoring & Observability (ML-specific)
    │   ├── Data Drift (Evidently, Alibi Detect, whylogs)
    │   ├── Concept Drift & Performance Decay
    │   ├── Feature/Prediction Distribution
    │   ├── Bias & Fairness Monitoring
    │   └── Explainability (SHAP, LIME, Captum)
    ├── CI/CD/CT for ML
    │   ├── CI: data validation, code tests, model unit tests
    │   ├── CD: deploy model artifact to staging/prod
    │   ├── CT (Continuous Training): retrain triggers
    │   └── Pipeline Orchestration (Kubeflow, Airflow, Metaflow, Flyte)
    ├── Governance & Lineage
    │   ├── Model Cards, Datasheets
    │   ├── Data & Model Lineage (OpenLineage, Marquez)
    │   ├── Access Control for Data/Models
    │   └── AI Regulations (EU AI Act, NIST AI RMF, GDPR)
    └── Platform Engineering
        ├── Internal MLOps Platforms ( Vertex AI, SageMaker, Azure ML, Databricks)
        ├── Self-hosted stacks (Kubeflow, MLflow + KServe)
        └── FinOps for ML (GPU cost, inference cost)
```

### 3.3 MLOps Tools (Quick Reference)

| Layer | Tools |
|---|---|
| Data Engineering | Airflow, Dagster, Prefect, dbt, Spark, Flink, Kafka, Delta/Iceberg |
| Data Quality | Great Expectations, Soda, Deequ, Monte Carlo |
| Experiment Tracking | MLflow, Weights & Biases, Neptune, ClearML, Aim |
| Data/Model Versioning | DVC, lakeFS, Pachyderm, Git-LFS |
| Feature Store | Feast, Tecton, Vertex Feature Store, Databricks Feature Store |
| Training | Ray, Horovod, DeepSpeed, FSDP, Optuna, Kubeflow Training |
| Notebook/IDE | Jupyter, VSCode, Colab, Hex, Databricks Notebooks |
| Orchestration | Kubeflow Pipelines, Airflow, Metaflow, Flyte, Argo Workflows |
| Model Serving | KServe, Seldon, BentoML, Triton, vLLM, TF Serving, TorchServe |
| Vector DB (LLM/RAG) | Milvus, Weaviate, Qdrant, Pinecone, pgvector |
| Monitoring | Evidently, whylogs, Alibi Detect, Arize, Fiddler, WhyLabs |
| Explainability | SHAP, LIME, Captum, InterpretML |
| Governance | OpenLineage, Marquez, Unity Catalog, Datahub, Amundsen |
| Platforms | Vertex AI, SageMaker, Azure ML, Databricks, Domino |
| Cost/FinOps | Run:AI, Cast AI, Vantage, Kubecost |

### 3.4 MLOps Pipeline (Where Each Tool Fits)

```
Data Sources ─▶ [Ingest · DQ] ─▶ Feature Store ─▶ Train (Experiment tracking) ─▶
Model Registry ─▶ [Eval · Bias Check] ─▶ Stage ─▶ Deploy (Canary/Shadow) ─▶
Serve (Online/Batch) ─▶ Monitor (Drift · Perf · Bias) ─▶ Trigger Retrain (CT) ─▶ ...
```

### 3.5 Maturity Model (Google-style)

| Level | Description | Markers |
|---|---|---|
| 0 | Manual | Notebooks, manual handoff |
| 1 | ML Pipeline Dev | Training automated, deployment manual |
| 2 | ML Pipeline Ops | CI/CD + automated retraining on triggers |
| 3 | Full MLOps | CI/CD/CT, drift-triggered retraining, multi-model serving |

### 3.6 Learning Path (Suggested Order)
1. DevOps foundation (Linux, Git, CI/CD, containers, K8s, cloud)
2. Python + SQL + statistics fundamentals
3. Data engineering: Airflow + dbt + a warehouse (Snowflake/BigQuery)
4. Classical ML with scikit-learn; one DL framework (PyTorch)
5. Experiment tracking (MLflow) and pipeline orchestration (Kubeflow or Airflow)
6. Model packaging (ONNX, Docker) and serving (FastAPI → KServe/Triton)
7. Feature store basics (Feast)
8. Drift + performance monitoring (Evidently)
9. CI/CD for ML: data validation, model eval gates in CI
10. Governance: model cards, lineage, access control
11. Cost/FinOps for GPU & inference
12. Domain specialization (LLM/RAG, CV, RecSys) or platform engineering

---

## 4. Side-by-Side Comparison

### 4.1 Philosophy

| | DevOps | DevSecOps | MLOps |
|---|---|---|---|
| Primary goal | Faster, reliable software delivery | Delivery that is provably secure | Delivery + lifecycle of ML systems |
| Loop | Plan → Build → Test → Release → Deploy → Monitor → Feedback | Same + **Security gates at every step** | Same + **Data → Train → Serve → Monitor → Retrain** |
| Failure mode addressed | Release friction, outages | Breaches, supply-chain attacks, compliance gaps | Model drift, silent decay, reproducibility |
| Cultural shift | Dev ↔ Ops | Dev ↔ Ops ↔ **Security** | Dev ↔ Ops ↔ **Data Science** ↔ **Business** |

### 4.2 Skills Overlap Matrix

| Skill Area | DevOps | DevSecOps | MLOps |
|---|:-:|:-:|:-:|
| Linux / Networking | ★★★ | ★★★ | ★★ |
| Git / Source Control | ★★★ | ★★★ | ★★★ |
| CI/CD | ★★★ | ★★★ | ★★★ |
| Containers / Kubernetes | ★★★ | ★★★ | ★★★ |
| IaC | ★★★ | ★★★ | ★★ |
| Observability | ★★★ | ★★★ | ★★★ (incl. drift) |
| Cloud | ★★★ | ★★★ | ★★★ |
| Security Engineering | ★ | ★★★ | ★★ |
| Data Engineering | ★ | ★ | ★★★ |
| Statistics / ML | ✕ | ✕ | ★★★ |
| Policy/Compliance as Code | ★ | ★★★ | ★★ |
| Feature/Model Stores | ✕ | ✕ | ★★★ |

### 4.3 Tool Overlap Matrix

| Category | DevOps | DevSecOps | MLOps |
|---|---|---|---|
| GitHub Actions / GitLab CI | ✔ | ✔ | ✔ |
| Docker / Kubernetes | ✔ | ✔ | ✔ |
| Terraform | ✔ | ✔ | ✔ (less) |
| Prometheus / Grafana | ✔ | ✔ | ✔ |
| Vault (Secrets) | ✔ | ✔✔ | ✔ |
| Trivy / Snyk / Semgrep | – | ✔ | ✔ (image/code) |
| Falco / OPA / Sigstore | – | ✔ | ✔ (admission) |
| MLflow / W&B | – | – | ✔ |
| Kubeflow / KServe / Triton | – | – | ✔ |
| Feast / Tecton | – | – | ✔ |
| Evidently / whylogs | – | – | ✔ |
| OWASP ZAP / Burp | – | ✔ | – |
| Airflow / Spark / dbt | – | – | ✔ |

### 4.4 What Gets Added (Δ Summary)

| Over DevOps baseline | DevSecOps adds | MLOps adds |
|---|---|---|
| Threat modeling, SAST/DAST/SCA | ✔ | – |
| Container/Cloud posture mgmt | ✔ | partial |
| Policy as Code (OPA/Kyverno) | ✔ | ✔ |
| Supply chain (SBOM, Sigstore, SLSA) | ✔ | partial |
| IR, forensics, SIEM/SOAR | ✔ | – |
| Data engineering + DQ | – | ✔ |
| Experiment + model registry | – | ✔ |
| Feature store | – | ✔ |
| Model serving (KServe/Triton) | – | ✔ |
| Drift + bias + explainability | – | ✔ |
| CT (continuous training) | – | ✔ |
| AI governance / model cards | – | ✔ |

### 4.5 Pipeline Comparison

```
DevOps:        Code → Build → Test → Deploy → Monitor

DevSecOps:     Code → [SAST·Secrets] → Build → [SCA·Image Scan] →
               [Sign·SBOM] → Deploy → [Policy Gate] → Monitor → [SIEM/CSPM]

MLOps:         Data → [DQ] → Feature → Train → [Eval·Bias] → Registry →
               Deploy (Canary/Shadow) → Serve → [Drift·Perf] → Retrain
```

### 4.6 Certifications (Optional, Indicative)

| Discipline | Beginner | Intermediate | Advanced |
|---|---|---|---|
| DevOps | AWS Cloud Practitioner, LFCT | CKA, Terraform Associate, RHCE | SRE Foundation, AWS DevOps Pro |
| DevSecOps | Security+, CC (ISC2) | CKS, CSSLP, GWAPT | OSCP, CCSP, SABSA |
| MLOps | ML basics (Andrew Ng, Fast.ai) | AWS ML Specialty, Kubeflow badges | – (vendor-heavy; deep projects) |

---

## 5. Choosing a Path

- **Start with DevOps** in all three cases — it is the substrate.
- **Choose DevSecOps** if your systems handle PII, payments, regulated workloads, or you face active threats.
- **Choose MLOps** if your product depends on models that must be retrained, monitored, and governed.
- Many real platforms need **both** — a "secure ML platform" combines the two layers.

---

## 6. References / Further Reading
- Google Cloud — *MLOps: Continuous delivery and automation pipelines*
- Microsoft / Azure — *MLOps maturity model*
- CNCF — *TAG App Delivery, TAG Security* whitepapers
- OWASP — *Top 10, SAMM, ASVS*
- NIST — *SSDF (SP 800-218), AI RMF*
- SLSA — *Supply-chain Levels for Software Artifacts*
- Linux Foundation — *CKS, CKA, LFCT, MLOps + AI Foundations*
