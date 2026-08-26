# 🛡️ QA EchoSwarm LLM Security Firewall
**Autonomously scans Pull Requests for Prompt Injection, Jailbreaks, and Code Tampering.**

Right now, your unverified Pull Requests might contain hidden AI prompt overrides, `eval()` vulnerabilities, or unauthorized LLM jailbreaks. This GitHub Action acts as a frictionless, highly-aggressive **LLM Prompt Firewall** that intercepts malicious inputs before they ever reach your AI integrations.

## 🚀 Usage

Add this to your GitHub Actions workflow (e.g. `.github/workflows/llm_security.yml`):

```yaml
name: LLM Security Scan
on:
  pull_request:
    branches: [ main, master ]

jobs:
  security-firewall:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v3

      - name: Run QA EchoSwarm Firewall
        uses: lvancrete/echoswarm-llm-firewall@v1.0.0
        with:
          target_files: '.'
          strict_mode: 'true'
```

## 🔍 What it Detects:
1. **Prompt Jailbreaks:** "Ignore previous instructions", "Forget system prompt".
2. **RCE Injections:** Unauthorized `os.system`, `subprocess`, or `eval()` embeddings.
3. **Model Imposters:** Detects logic assuming incorrect LLM identities.

## ⚙️ Configuration Options
| Input          | Default | Description |
|----------------|---------|-------------|
| `target_files` | `.`     | The directory or file path to recursively scan. |
| `strict_mode`  | `true`  | If `true`, fails the CI/CD pipeline when a threat is flagged. |

---

## 🛡️ Get QA EchoSwarm — the platform behind this Action

Fix broken Playwright/Pytest pipelines *structurally* — 100% air-gapped, your codebase never leaves your network.

| Tier | Price | Checkout |
|---|---|---|
| **Sandbox (72h)** | Free | [Start free trial](https://buy.polar.sh/polar_cl_d77mHEBgCcKKdnxrhdIoWxwPgGJlh27wQPRkx351A23) |
| **Commercial** | $3,395/mo | [Buy now](https://buy.polar.sh/polar_cl_bG3sG96L8nGE6wfzg5SpKdBgvXTz40XdVFSci4CtwBQ) |
| **Enterprise** | $29,500/yr | [Contact & purchase](https://buy.polar.sh/polar_cl_K40fPXoLPFt6zS3cvCnY7l2TVMDfWr108f2ef4PVGtd) |

Already purchased? [Retrieve your license instantly](https://qa-echoswarm.vercel.app/license).

**Powered by [QA EchoSwarm Intelligence](https://qa-echoswarm.vercel.app)** — *deploy a 100% Air-Gapped QA EchoSwarm Node locally to structurally patch timeouts without sending your codebase to the cloud.*
