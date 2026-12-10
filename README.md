# Customer Onboarding & API Plan Gatekeeper (`onboarding-gatekeeper-cli`)

A zero-dependency Python command-line utility for **Forward Deployed Engineers (FDEs), Solutions Architects, and B2B Onboarding Teams** to validate new customer workspaces, assign plan tiers, route data-residency regions, and audit worker pod capacity before launch.

## Why This Exists
When onboarding a new B2B customer, engineers manually verify seat counts, security/DPA sign-offs, regional hosting requirements, and server pod sizing. `onboarding-gatekeeper-cli` turns those pre-flight checks into a fast, repeatable terminal workflow with clear provisioning readiness output.

## Features
- **Seat Count & Input Validation:** Ensures company names are present and requested seats fall within valid self-serve bounds (`1–5,000`).
- **Automated Plan Tier Assignment:** Maps seat volume into clear tiers (`Starter Solo`, `Growth Team`, `Business Scale`, or `Enterprise Dedicated`).
- **Data-Residency Cluster Routing:** Routes region codes (`us`, `eu`, `in`/`india`/`apac`) to dedicated regional cloud clusters (`us-east-1`, `eu-central-1`, `ap-south-1`), flagging unmapped regions for manual compliance review.
- **Compliance & Provisioning Gate:** Confirms security/DPA sign-off and target region readiness before approving automated provisioning.
- **Pod Capacity Parity Check:** Uses modulo arithmetic to verify whether customer seats divide evenly across dedicated worker pods or leave overflow seats requiring an extra buffer pod.
- **Zero External Dependencies:** Written in pure Python standard library primitives—runs anywhere Python 3.10+ is installed.

## Quick Start

1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/onboarding-gatekeeper-cli.git
   cd onboarding-gatekeeper-cli