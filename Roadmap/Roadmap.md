---
note: Roadmap
---

# AppSec + DevSecOps Roadmap (Trackable)

From QA Lead (automation) to Application Security / DevSecOps Engineer.

About 14 months at 5 to 7 hours per week.

**How to track:** change `- [ ]` to `- [x]` when done. Most editors (VS Code, Obsidian, GitHub, Typora) render these as clickable checkboxes. Fill in the dates and notes as you go.

**Rules**

- Work phases in order. Never skip the **Output** items; they are your portfolio.
- Bad day rule: 10 minutes, never zero.
- Verify tool names, exam versions and fees on official sites.

---

## Progress Dashboard

Update this table at the end of every month.

| Phase               | Planned              | Started | Finished | Done % | Notes |
| ------------------- | -------------------- | ------- | -------- | ------ | ----- |
| 0. Setup            | Nov 2026             |         |          |        |       |
| 1. Foundations      | Dec 2026 to Jan 2027 |         |          |        |       |
| 2. AppSec core      | Feb to May 2027      |         |          |        |       |
| 3. DevSecOps        | Jun to Sep 2027      |         |          |        |       |
| 4. Advanced and job | Oct 2027 to Jan 2028 |         |          |        |       |

**Streak tracker:** current streak: ___ days | longest streak: ___ days

**Labs completed:** ___ / 100 | **Projects completed:** ___ / 7 | **Certs passed:** ___ / 3

---

## Phase 0: Setup (Month 0, Nov 2026)

Target dates: start ______ finish ______

### Accounts

- [ ] GitHub account (public repo `security-journey` with folders: notes, labs, projects, reports)
- [ ] PortSwigger Web Security Academy account
- [ ] TryHackMe account
- [ ] Microsoft Learn profile
- [ ] AWS free tier account (set billing alarm first)
- [ ] Hack The Box Academy account (optional)

### Tools installed

- [ ] Docker Desktop
- [ ] VS Code
- [ ] Git
- [ ] Burp Suite Community
- [ ] OWASP ZAP
- [ ] Postman
- [ ] Python 3
- [ ] Linux VM or WSL

### Habit

- [ ] Fixed daily time slot chosen: ______ (put it on calendar)
- [ ] Told one person my plan: ______
- [ ] Created weekly review reminder (Sunday)

---

## Phase 1: Foundations (Months 1 to 2)

Target dates: start ______ finish ______

### Module 1.1 Networking

- [ ] OSI and TCP/IP layers
- [ ] IP addressing, subnets, ports
- [ ] DNS, DHCP, NAT
- [ ] Firewalls, proxies, load balancers
- [ ] HTTP in depth: methods, status codes, headers, cookies, caching
- [ ] HTTPS and TLS handshake
- [ ] Certificates and certificate authorities
- [ ] Same-origin policy and CORS
- [ ] Tools practised: Wireshark, curl, nmap (basic), dig

### Module 1.2 Linux and command line

- [ ] File system, permissions, users and groups, sudo
- [ ] Processes, services (systemd), cron, logs
- [ ] grep, awk, sed, find, pipes, redirects
- [ ] SSH keys, scp, basic hardening
- [ ] Bash scripting basics

### Module 1.3 Programming for security

- [ ] Python basics: files, requests library, JSON, regex
- [ ] Wrote a small scanner or script in Python
- [ ] Read code in one web stack (Java Spring, Node.js or Python Flask/Django)
- [ ] Git: branches, pull requests, hooks, reading diffs

### Module 1.4 Web fundamentals

- [ ] HTML, JavaScript, DOM, browser dev tools
- [ ] REST, JSON, GraphQL basics
- [ ] Sessions, cookies, tokens, JWT structure
- [ ] Authentication versus authorisation

### Module 1.5 Cryptography basics

- [ ] Hashing, salting, password storage (bcrypt, Argon2)
- [ ] Symmetric versus asymmetric encryption, key exchange
- [ ] Digital signatures, PKI, certificates
- [ ] Encoding versus encryption versus hashing
- [ ] Key management basics (KMS)

### Module 1.6 Security fundamentals

- [ ] CIA triad, AAA, least privilege, defence in depth, zero trust
- [ ] Threat, vulnerability, risk, exploit, attack surface
- [ ] CVE, CWE, CVSS, EPSS, NVD, CISA KEV list
- [ ] Responsible disclosure and bug bounty basics

### Practice

- [ ] 5 TryHackMe rooms (Pre-Security path)
- [ ] 5 more TryHackMe rooms (Web Fundamentals)
- [ ] 5 PortSwigger Apprentice labs

### Output

- [ ] Notes for each module (one page per module) committed to repo

**Month 1 review:** hours spent ___ | labs ___ | blockers ______

**Month 2 review:** hours spent ___ | labs ___ | blockers ______

---

## Phase 2: AppSec Core (Months 3 to 6)

Target dates: start ______ finish ______

### Module 2.1 OWASP Top 10 (2021 list; check if a newer edition exists)

For each item: understand how it works, a real example, manual detection, tool detection, the fix, and an automated test idea.

- [ ] A01 Broken Access Control
- [ ] A02 Cryptographic Failures
- [ ] A03 Injection
- [ ] A04 Insecure Design
- [ ] A05 Security Misconfiguration
- [ ] A06 Vulnerable and Outdated Components
- [ ] A07 Identification and Authentication Failures
- [ ] A08 Software and Data Integrity Failures
- [ ] A09 Security Logging and Monitoring Failures
- [ ] A10 Server-Side Request Forgery (SSRF)

### Module 2.2 OWASP API Security Top 10 (2023)

- [ ] API1 Broken Object Level Authorisation (BOLA)
- [ ] API2 Broken Authentication
- [ ] API3 Broken Object Property Level Authorisation
- [ ] API4 Unrestricted Resource Consumption
- [ ] API5 Broken Function Level Authorisation
- [ ] API6 Unrestricted Access to Sensitive Business Flows
- [ ] API7 SSRF
- [ ] API8 Security Misconfiguration
- [ ] API9 Improper Inventory Management
- [ ] API10 Unsafe Consumption of APIs

### Module 2.3 Vulnerability classes in depth

- [ ] SQL injection
- [ ] NoSQL injection
- [ ] OS command injection
- [ ] Server-side template injection (SSTI)
- [ ] XXE
- [ ] XSS: reflected, stored, DOM-based
- [ ] Content Security Policy
- [ ] CSRF and SameSite cookies
- [ ] IDOR and privilege escalation
- [ ] Path traversal
- [ ] File upload flaws
- [ ] Deserialisation flaws
- [ ] SSRF and open redirects
- [ ] Authentication flaws: brute force, password reset, MFA bypass, session fixation
- [ ] JWT attacks
- [ ] OAuth 2.0 and OpenID Connect misconfigurations
- [ ] SAML basics
- [ ] Race conditions
- [ ] HTTP request smuggling and cache poisoning
- [ ] Clickjacking
- [ ] CORS misconfiguration
- [ ] WebSockets
- [ ] GraphQL specific issues
- [ ] Business-logic flaws

### Module 2.4 Secure coding

- [ ] Input validation, output encoding
- [ ] Parameterised queries
- [ ] Secure error handling and logging (no secrets in logs)
- [ ] Secrets handling and configuration
- [ ] Secure headers: CSP, HSTS, X-Content-Type-Options, X-Frame-Options
- [ ] Dependency hygiene
- [ ] Language-specific secure coding for my main stack: ______
- [ ] Read relevant OWASP Cheat Sheets

### Module 2.5 Standards and frameworks

- [ ] OWASP ASVS (levels 1 to 3)
- [ ] OWASP SAMM and BSIMM overview
- [ ] NIST SSDF
- [ ] Secure SDLC and shift-left
- [ ] Security requirements and abuse cases
- [ ] MASVS awareness (mobile)

### Module 2.6 Threat modelling

- [ ] Data flow diagrams and trust boundaries
- [ ] STRIDE
- [ ] Attack trees
- [ ] PASTA and LINDDUN awareness
- [ ] Tools: OWASP Threat Dragon, Microsoft Threat Modeling Tool
- [ ] Rating risk, mitigations, residual risk

### Module 2.7 Security testing types

- [ ] SAST, DAST, IAST, SCA, RASP, fuzzing (what each finds and misses)
- [ ] Manual secure code review
- [ ] Pentest methodology: scoping, recon, testing, reporting

### Module 2.8 Vulnerability management

- [ ] Triage, severity versus real risk, false positives
- [ ] Remediation SLAs, risk acceptance, exception process
- [ ] Writing findings: title, description, impact, steps, fix, references
- [ ] Giving developers code-level guidance

### Tools learned

- [ ] Burp Suite Community
- [ ] OWASP ZAP
- [ ] Postman
- [ ] ffuf
- [ ] Nuclei
- [ ] sqlmap (labs only)
- [ ] Semgrep
- [ ] jwt_tool

### Practice targets

- [ ] PortSwigger Apprentice labs complete
- [ ] 30 PortSwigger Practitioner labs
- [ ] OWASP Juice Shop (50 challenges)
- [ ] DVWA
- [ ] WebGoat
- [ ] crAPI
- [ ] VAmPI

### Outputs

- [ ] Juice Shop pentest-style report (at least 10 findings) in repo
- [ ] Threat model for a sample application (diagram plus STRIDE table)
- [ ] Entry certification passed: ______ (exam date: ______)

**Monthly reviews**

- Month 3: hours ___ | labs ___ | blockers ______
- Month 4: hours ___ | labs ___ | blockers ______
- Month 5: hours ___ | labs ___ | blockers ______
- Month 6: hours ___ | labs ___ | blockers ______

---

## Phase 3: DevSecOps (Months 7 to 10)

Target dates: start ______ finish ______

### Module 3.1 CI/CD fundamentals

- [ ] Pipeline stages: build, test, scan, package, deploy
- [ ] GitHub Actions
- [ ] GitLab CI and Jenkins awareness
- [ ] Runners, secrets in pipelines, environments, approvals
- [ ] Branch protection, code owners, signed commits

### Module 3.2 Security gates in the pipeline

- [ ] Pre-commit hooks: Gitleaks, detect-secrets
- [ ] SAST: Semgrep, CodeQL, SonarQube, Bandit, Find Security Bugs
- [ ] SCA: Dependency-Check, Dependabot, Renovate, OSV-Scanner, Snyk free tier
- [ ] Secret scanning: Gitleaks, TruffleHog
- [ ] DAST: ZAP baseline and full scan, Nuclei
- [ ] API fuzzing: Schemathesis, RESTler awareness
- [ ] Break-the-build policy: thresholds, severity rules, exception workflow
- [ ] SARIF reports and code scanning dashboards

### Module 3.3 Containers

- [ ] Docker images, layers, registries
- [ ] Dockerfile best practices
- [ ] Hardening: non-root, minimal and distroless images, read-only file systems, dropped capabilities
- [ ] Scanning with Trivy and Grype
- [ ] CIS Docker Benchmark
- [ ] Image signing and trusted registries

### Module 3.4 Kubernetes security

- [ ] Architecture: control plane, nodes, pods, services
- [ ] RBAC, service accounts, namespaces
- [ ] Network policies
- [ ] Pod Security Standards
- [ ] Secrets in Kubernetes
- [ ] Admission control: OPA Gatekeeper, Kyverno
- [ ] kube-bench
- [ ] Falco runtime detection
- [ ] Practised on kind or minikube
- [ ] Kubernetes Goat exercises

### Module 3.5 Infrastructure as code

- [ ] Terraform fundamentals
- [ ] CloudFormation and Ansible awareness
- [ ] Scanning with Checkov, Trivy config, KICS, tfsec
- [ ] Common misconfigurations: public buckets, open security groups, wide IAM, unencrypted storage
- [ ] Policy as code: OPA/Rego, Conftest

### Module 3.6 Cloud security (AWS first, Azure awareness)

- [ ] Shared responsibility model
- [ ] IAM: users, roles, policies, least privilege, MFA, access analyser
- [ ] VPC, security groups, network design
- [ ] S3 and storage security, KMS, Secrets Manager
- [ ] CloudTrail, Config, GuardDuty, Security Hub
- [ ] CIS Benchmarks and Well-Architected security pillar
- [ ] Pipeline-to-cloud authentication with OIDC (no long-lived keys)

### Module 3.7 Secrets management

- [ ] Why secrets leak, rotation, short-lived credentials
- [ ] HashiCorp Vault basics
- [ ] AWS Secrets Manager and cloud KMS
- [ ] Handling a leaked secret: revoke, rotate, clean history

### Module 3.8 Software supply chain security

- [ ] SBOM with Syft, CycloneDX, SPDX
- [ ] SLSA framework and build provenance
- [ ] Sigstore and cosign signing
- [ ] Dependency pinning, typosquatting, dependency confusion
- [ ] Pipeline hardening: least-privilege tokens, pinned actions, protected branches

### Module 3.9 Monitoring, logging and response

- [ ] Security logging design and log integrity
- [ ] SIEM basics (Splunk or Elastic awareness)
- [ ] Alerts and runbooks
- [ ] Incident response lifecycle
- [ ] Basic detection ideas

### Module 3.10 Governance and compliance

- [ ] ISO 27001, SOC 2, PCI DSS awareness
- [ ] GDPR and India DPDP Act 2023 awareness
- [ ] Mapping controls to pipeline evidence
- [ ] DevSecOps metrics: MTTR, vulnerability escape rate, scan coverage, SLA adherence

### Outputs (public repos, each with README and screenshots)

- [ ] Project 1: Secure GitHub Actions pipeline (Gitleaks, Semgrep, dependency scan, Trivy, ZAP) on a sample app
- [ ] Project 2: Terraform AWS setup scanned with Checkov, fixes documented
- [ ] Project 3: Hardened Kubernetes deployment (network policies, RBAC, Kyverno, kube-bench)
- [ ] Project 4: SBOM generation and cosign image signing in pipeline
- [ ] Certification passed: ______ (exam date: ______)

**Monthly reviews**

- Month 7: hours ___ | projects ___ | blockers ______
- Month 8: hours ___ | projects ___ | blockers ______
- Month 9: hours ___ | projects ___ | blockers ______
- Month 10: hours ___ | projects ___ | blockers ______

---

## Phase 4: Advanced and Job (Months 11 to 14)

Target dates: start ______ finish ______

### Advanced topics

- [ ] Microservices security: mTLS, service mesh basics
- [ ] API gateways, WAF, rate limiting
- [ ] Zero trust architecture
- [ ] Secure architecture review practice (reviewed one design doc)
- [ ] Security champions: planned a lunch-and-learn
- [ ] Incident response playbook written
- [ ] OWASP Top 10 for LLM Applications studied
- [ ] Mobile awareness (OWASP MASTG intro), optional

### Outputs

- [ ] Project 5: Automated API security test suite (BOLA, auth, mass assignment, rate limits)
- [ ] Project 6: Security test of a simple LLM app with documented findings
- [ ] Project 7 (optional): Security architecture review write-up

### Soft skills

- [ ] Wrote 3 clear findings with fixes
- [ ] Practised explaining a risk to a non-technical manager
- [ ] Wrote a one-page risk summary
- [ ] Practised a developer conversation about a vulnerability

---

## Certification Tracker

| Cert                             | Target date         | Exam booked | Study started | Result |
| -------------------------------- | ------------------- | ----------- | ------------- | ------ |
| eJPT or Security+ (first)        | Month 6             | [ ]         | [ ]           |        |
| BSCP                             | after strong labs   | [ ]         | [ ]           |        |
| AWS Security Specialty or AZ-500 | Month 13            | [ ]         | [ ]           |        |
| CSSLP or CKS (specialist)        | after job           | [ ]         | [ ]           |        |
| CISSP (later)                    | when experience met | [ ]         | [ ]           |        |

Book the exam date before you start studying.

---

## Job Search Tracker

**Titles:** Application Security Engineer, Product Security Engineer, DevSecOps Engineer, Security Automation Engineer, Security SDET, Cloud Security Engineer (junior)

### Preparation

- [ ] Resume headline: "Test Automation Lead with application security testing"
- [ ] Quantified results added (pipelines, vulnerabilities found, coverage, time saved)
- [ ] GitHub portfolio linked at the top
- [ ] LinkedIn updated
- [ ] 3 mock interviews done

### Interview topics

- [ ] OWASP Top 10 and API Top 10 with fixes
- [ ] Securing a CI/CD pipeline from scratch
- [ ] SAST versus DAST versus SCA and their limits
- [ ] Threat model of a login system
- [ ] JWT, OAuth flows and common flaws
- [ ] Container and Kubernetes hardening basics
- [ ] Triage: 500 findings and one week
- [ ] Behavioural: developer conflict, deadlines, risk acceptance

### Applications log

| Date | Company | Role | Source | Status | Next step |
| ---- | ------- | ---- | ------ | ------ | --------- |
|      |         |      |        |        |           |
|      |         |      |        |        |           |
|      |         |      |        |        |           |
|      |         |      |        |        |           |
|      |         |      |        |        |           |

Target: 5 to 10 applications per week from Month 8. Do not resign before an offer.

---

## Milestone Checkpoints

- [ ] Month 3: 30 labs done, notes repo public
- [ ] Month 6: Juice Shop report, threat model and entry cert done
- [ ] Month 8: Secure pipeline project public, applications started
- [ ] Month 10: Kubernetes, IaC and supply chain projects done
- [ ] Month 12: Interviews in progress
- [ ] Month 14: Offer in hand

If you fall behind, drop optional items (mobile, Jenkins, extra clouds). Never drop the outputs.

---

## Weekly Review Template

Copy this block every Sunday.

```
Week of: ______
Hours studied: ___   Days active: ___/7
Completed: ______
Labs done: ___
Stuck on: ______
Next week's one goal: ______
Energy (1-5): ___
```

---

## Free Resources

PortSwigger Web Security Academy, OWASP Cheat Sheet Series, OWASP ASVS and Testing Guide, TryHackMe, Hack The Box Academy, Microsoft Learn, AWS Skill Builder, Kubernetes official docs, GitHub Skills, Kubernetes Goat, OWASP Juice Shop documentation.
