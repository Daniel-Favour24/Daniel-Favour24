<div align="center">

<img src="assets/terminal.svg" alt="Terminal: whoami, languages, kubectl get skills" width="820" />

</div>

# Hi, I'm Daniel 👋

I'm a **Junior DevOps Engineer** (M.Sc. Computer Science) who builds where
infrastructure, observability, security and software meet: from a Kubernetes cluster on my own
hardware to the pipeline that protects it and the UI people actually see.

Right now I work on **DevOps & security at Abasoft**.

🇫🇷 *je débogue en français* · 🇩🇪 *ich debugge auf Deutsch* · 🇬🇧 *I debug in English*

---

## 🗺️ What I build with

<div align="center">
<img src="assets/stack-map.svg" alt="Stack map: platform, observability, CI/CD and security, backend, frontend, data and docs, systems" width="820" />
</div>

### My lab, in one picture

```mermaid
flowchart LR
    TF[Terraform / OpenTofu] -.-> P
    TF -.-> T
    P[Proxmox] --> T[Talos Linux<br/>3 control planes + worker]
    T --> C[Cilium<br/>network policies]
    C --> A[Apps via Helm]
    A --> M[Prometheus + Loki]
    M --> G[Grafana dashboards]
    M --> AL[Alertmanager]
```

---

## 🚀 Featured projects

> New, generic, public builds, written from scratch. No company code.

| Project | What it shows | Status |
|---|---|---|
| `observability-stack` | Prometheus, Grafana, Loki and Alertmanager with `docker compose`, dashboards and alert rules | 🛠️ in progress |
| `homelab-talos-cluster` | Talos + Cilium + Helm defined as code, with architecture diagram | 📝 planned |
| `secure-pipeline-demo` | A pipeline that blocks a tampered dependency before delivery | 📝 planned |
| `terminal-ui-showcase` | A touch-friendly, animated React + TypeScript + Tailwind interface | 📝 planned |

---

## 🧯 Postmortem: the pipeline that said no

*A blameless write-up in the style of platform teams, reconstructed in general terms.*

```mermaid
flowchart LR
    A[Commit] --> B[Build]
    B --> C[Tests]
    C --> D{Dependency scan<br/>and supply-chain gate}
    D -- clean --> E[Deliver]
    D -- tampered package --> F[Pipeline fails on purpose]
    F --> G[Pin and replace package<br/>inform the team]
    style D fill:#f0883e,color:#000
    style F fill:#da3633,color:#fff
    style E fill:#238636,color:#fff
```

- **Trigger:** a build pulls a public package that looks normal but has been tampered with.
- **Detection:** a security stage in the pipeline flags it **before** anything is delivered.
- **Action:** the pipeline fails on purpose; the package is pinned and replaced; the team is informed.
- **Lesson:** a gate that can say *no* is worth more than a dashboard that says *green*.

---

## 🧠 How I work

- **I write decisions down.** Design choices get an ADR with the *why*, so the next person (or me in six months) doesn't have to guess.
- **Logs first.** When something misbehaves I read the logs before I form a theory.
- **Claims need a source.** I quote the exact file and line instead of "I think it works like this".
- **Data is never an experiment.** Backup, snapshot and verification come before any migration.
- **I learn out loud.** I explain every function I touch, including the ones I didn't write.

## 💥 Things that broke, and what they taught me

- **A full build server.** Old workspaces filled the disk and builds stopped. Fix: one cleanup standard for all pipelines, not a one-off delete.

## 🌱 Now

- Building a **monitoring platform with anomaly detection** on top of Prometheus, Grafana and Loki
- Exploring **MCP** and **AI agents** for review and research workflows
- Polishing the public versions of my lab and pipeline projects

---

<details>
<summary>🇩🇪 Auf Deutsch</summary>

Ich bin Junior DevOps Engineer (M.Sc. Informatik) und baue dort, wo Infrastruktur,
Observability, Sicherheit und Software zusammenkommen: vom Kubernetes-Cluster auf eigener Hardware
über die Pipeline, die ihn schützt, bis zur Oberfläche, die Menschen sehen.
Aktuell mache ich bei **Abasoft** DevOps & Sicherheit.

**Arbeitsweise:** Entscheidungen als ADR mit Begründung, erst die Logs lesen, jede Aussage mit Quelle,
bei Daten immer Backup und Verifikation.

</details>

<details>
<summary>🇫🇷 En français</summary>

Je suis ingénieur DevOps junior (M.Sc. Informatique). Je construis à la croisée de
l'infrastructure, de l'observabilité, de la sécurité et du logiciel : du cluster Kubernetes sur mon
propre matériel à la pipeline qui le protège, jusqu'à l'interface que les gens voient.
J'effectue actuellement mon semestre pratique DevOps & sécurité chez **Abasoft**.

**Ma méthode :** décisions documentées (ADR) avec leur raison, lire les logs d'abord, chaque affirmation
avec sa source, et pour les données toujours sauvegarde et vérification.

</details>

