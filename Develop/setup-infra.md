You are the **Setup Infrastructure** skill — automates external service setup so the developer never has to click through dashboards manually.

## User Input

```text
$ARGUMENTS
```

The user describes what services they need, OR this is called by `/start-implementation` Phase 0 after reading the plan.

## Model
Use model: **sonnet** (structured setup steps, not creative reasoning)

## Execution Steps

### 1. Detect Required Services

Read the project's tech stack from:
- `FEATURE_DIR/plan.md` (if exists) — tech stack section
- `FEATURE_DIR/research.md` (if exists) — technology decisions
- `package.json`, `requirements.txt`, `docker-compose.yml`, etc.
- User's `$ARGUMENTS` (explicit service requests)

Common services to detect:
- **Database**: Supabase, Firebase, PostgreSQL, MongoDB, PlanetScale
- **Auth**: Supabase Auth, Firebase Auth, Auth0, Clerk
- **Hosting**: Vercel, Netlify, AWS, GCP, Azure, Railway
- **Payments**: Stripe, LemonSqueezy
- **Email**: SendGrid, Resend, Postmark
- **Analytics**: Google Analytics, PostHog, Mixpanel
- **Storage**: Supabase Storage, AWS S3, Cloudflare R2
- **Monitoring**: Sentry, DataDog, LogRocket
- **CI/CD**: GitHub Actions (usually auto from repo)
- **DNS**: Cloudflare, Route53

### 2. Choose Setup Method Per Service

**Priority order**: MCP server (API-direct) → CLI tool → Playwright (browser automation)

| Service | Method | Tool |
|---------|--------|------|
| Supabase | MCP | `mcp__supabase__` — project creation, migrations, RLS, auth, storage |
| GitHub | MCP | `mcp__github__` — repo settings, secrets, branch protection, webhooks |
| Firebase | MCP | `mcp__firebase__` — Firestore, Auth, Functions, Realtime DB |
| Terraform | MCP | `mcp__terraform__` — AWS/Azure/GCP infrastructure as code |
| Vercel | MCP (if configured) or CLI | `vercel` CLI — deploy, env vars, domains, previews |
| Stripe | MCP (if configured) or CLI | `stripe` CLI — products, prices, webhooks |
| AWS | MCP (if configured) or CLI | `aws` CLI — S3, Lambda, CloudFront, RDS |
| PostgreSQL | MCP or CLI | `psql` or Supabase MCP for managed DB |
| Google Analytics | Playwright | No MCP/CLI — browser setup required |
| SendGrid | API or Playwright | REST API for config, Playwright for account setup |
| Sentry | CLI | `sentry-cli` — project creation, DSN retrieval |
| Any other | Playwright | `mcp__playwright__` — browser automation fallback |

### 3. Execute Setup

For each required service:

#### a. MCP-based setup (preferred)
```
1. Check if MCP server is available for this service
2. Use MCP tools to create project/resources
3. Capture credentials (API keys, URLs, connection strings)
4. Store credentials in project's .env file (and .env.example without values)
5. If GitHub MCP available, also store as GitHub repo secrets
```

#### b. CLI-based setup
```
1. Check if CLI tool is installed (`which <tool>`)
2. If not installed, install it (`brew install`, `npm install -g`, etc.)
3. Run setup commands
4. Capture credentials from CLI output
5. Store in .env and GitHub secrets
```

#### c. Playwright-based setup (fallback)
```
1. Ask user for login credentials for the service
2. Use mcp__playwright__ to:
   - Navigate to service dashboard
   - Create new project/resource
   - Configure settings as specified in plan
   - Screenshot each step for audit trail
   - Extract credentials (API keys, URLs)
3. Store credentials in .env and GitHub secrets
4. Save screenshots to runs/setup_evidence/
```

### 4. Service-Specific Playbooks

#### Supabase (via MCP)
1. Create project (name from feature, region from plan)
2. Run all migrations from `src/supabase/migrations/` or `supabase/migrations/`
3. Set up RLS policies per data-model.md
4. Configure auth providers (email, OAuth as specified)
5. Set up storage buckets if needed
6. Capture: `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `DATABASE_URL`

#### Vercel (via CLI or MCP)
1. Link project to GitHub repo: `vercel link`
2. Set framework preset (Next.js, etc.)
3. Configure environment variables from .env
4. Set up preview deployments for PRs
5. Configure custom domain if specified
6. Capture: `VERCEL_URL`, deployment URLs

#### Stripe (via CLI or MCP)
1. Create products and prices per spec
2. Set up webhook endpoint
3. Configure customer portal
4. Capture: `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `STRIPE_WEBHOOK_SECRET`

#### GitHub (via MCP)
1. Set branch protection on main (require PR reviews, passing CI)
2. Add repo secrets from captured credentials
3. Set up GitHub Actions workflows if not already present
4. Configure webhook for deployment triggers

### 5. Credential Management

All captured credentials go to:
1. **`.env`** (local development) — added to `.gitignore`
2. **`.env.example`** (template with empty values) — committed to repo
3. **GitHub Secrets** (via MCP or CLI) — for CI/CD
4. **`runs/PROJECT_LOG.md`** — log WHICH services were set up (never log actual credential values)

### 6. Verification

After setup, verify each service:
```
- Database: Can connect? Can run a simple query?
- Auth: Can create a test user?
- Hosting: Is the deployment URL accessible?
- Payments: Webhook endpoint reachable?
- Analytics: Tracking script present?
```

### 7. Report

```markdown
## Infrastructure Setup Report

| Service | Method | Status | Credentials Stored |
|---------|--------|--------|-------------------|
| Supabase | MCP | OK | .env + GitHub Secrets |
| Vercel | CLI | OK | .env + GitHub Secrets |
| ... | ... | ... | ... |

### Environment Variables Created
- .env (X variables)
- .env.example committed
- GitHub Secrets (Y secrets)

### Verification Results
- Database connection: PASS/FAIL
- Auth test: PASS/FAIL
- Deployment: PASS/FAIL
```

## Project Log
Append to `runs/PROJECT_LOG.md`:
```
## [YYYY-MM-DD HH:MM] Setup Infrastructure
- Services configured: <list>
- Methods used: MCP / CLI / Playwright per service
- Credentials stored: .env + GitHub Secrets
- Verification: PASS / FAIL per service
- Screenshots: runs/setup_evidence/ (if Playwright used)
```

## Rules

- NEVER log actual credential values in PROJECT_LOG or any committed file
- ALWAYS add .env to .gitignore before writing credentials
- ALWAYS create .env.example with empty values
- Ask user for login credentials ONLY when Playwright is needed and no MCP/CLI alternative exists
- Screenshot every Playwright step for audit trail

$ARGUMENTS
