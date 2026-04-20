# [GUARD] Vercel Node Guardian: Self-Driving Infrastructure

## Project Overview
This PoC demonstrates an **Autonomous Kubernetes Health Workflow** designed for the "Self-Driving Infrastructure" vision at Vercel.

The "Node Guardian" is an intelligent orchestrator that monitors Kubernetes node conditions and automatically plans remediation actions (e.g., node recycles via Terraform or automated disk cleanup), ensuring 100% availability for global frontend deployments.

## [FEATURE] The Edge: Why This Matters for Vercel
*   **Self-Driving Operations:** Directly targets the Vercel 2026 goal of using AI/Agentic systems to manage compute infrastructure.
*   **Writing-First Culture:** Includes a technical design document (this README) that details the reasoning behind the autonomous logic.
*   **Infrastructure-as-Code Integration:** Designed to trigger downstream Terraform or GitHub Actions to resolve node-level incidents without manual intervention.

## [STACK] Technical Stack
*   **Language:** Python (Autonomous Logic Engine)
*   **Orchestration:** Kubernetes (EKS Integration)
*   **Domain:** SRE / Platform Reliability
*   **Lifecycle Management:** Terraform / Helm
*   **Management:** Makefile

## [START] How It Works
1.  **Monitor:** The engine ingest telemetry from Kubernetes Node conditions (Memory, Disk, Readiness).
2.  **Reason:** The logic engine classifies the failure type and determines the highest-confidence remediation path.
3.  **Act:** The system generates a resolution plan (e.g., Vertical Scaling for Memory pressure).
4.  **Validate:** The entire workflow is verified via a comprehensive test suite to ensure reliable decision-making in production.

## [SETUP] Local Verification
You can simulate the self-driving health audit locally:
```bash
# Run the autonomous health audit
make audit
```

---
**Built for the Vercel Infrastructure & SRE Teams.**
