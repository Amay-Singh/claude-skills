# Coding Standards Document

**Version**: 8.0  
**Prepared by**: Orchestrator Agent  
**Date**: 2026-02-23  
**Pipeline Version**: v8 Adaptive Architecture

## 1. Purpose
Define coding best practices for all agents to ensure reusability, low latency, high optimization, low code, high readability, and full scalability in any application, aligned with 2025 trends (e.g., DRY, YAGNI, Agile principles, AI-assisted coding).

## 2. Standards

### 2.1 Language-Specific Conventions
- Use **web_search** at initialization to fetch the latest coding conventions and style guides for [DETECTED_LANGUAGE].
- Adhere to the official or community-standard style guide for the chosen language.
- Use the detected/selected language's idiomatic patterns consistently throughout the codebase.
- AI-assisted code reviews and suggestions should follow the same conventions.

### 2.2 Readability
- Use clear, self-documenting naming (e.g., `calculateTotalPrice` over `calc`).
- Comments for complex logic only — code should be self-explanatory.
- Modular code: functions < 50 lines, classes < 200 lines.
- Consistent formatting enforced by language-appropriate linters.

### 2.3 Reusability
- Implement reusable components (e.g., abstract models, shared utilities like logging or auth modules).
- Extract common patterns into base classes or utility libraries.
- Design interfaces/protocols for pluggable components.

### 2.4 Optimization
- Use the stack's standard profiling tools (research via **web_search** if needed).
- Minimize dependencies — only add what's needed.
- Optimize algorithms: prefer O(n) over O(n²).
- Database: use indexes, avoid N+1 queries, leverage query optimization.
- Caching: use appropriate caching solutions for the stack.

### 2.5 Low Code
- Leverage the chosen framework's built-ins (ORM, scaffolding, generators, CLI tools).
- Use code generators and scaffolding tools for boilerplate.
- Prefer declarative over imperative patterns where possible.

### 2.6 Scalability
- Design for microservices or modular monoliths from the start.
- Use async/await patterns for I/O-bound operations.
- Implement message queues for background processing (e.g., Celery, RabbitMQ).
- Design stateless services for horizontal scaling.

### 2.8 Service Isolation (v8 — Route C / Enterprise)
- Each service must be independently buildable, testable, and deployable.
- Services communicate via APIs or message queues only — no direct imports between services.
- Shared code lives in `packages/` as installable dependencies, not copy-pasted.
- Each service has its own dependency manifest, Dockerfile, and test suite.
- API-first design: define contracts (OpenAPI/Swagger) before implementation.
- Use structured logging with service name + correlation ID for cross-service tracing.

### 2.7 2025 Trends
- Incorporate AI-assisted coding for efficiency using Claude models (Claude Opus 4.6 for architecture/planning, Claude Sonnet 4.6 for implementation).
- Adhere to DRY (Don't Repeat Yourself), YAGNI (You Aren't Gonna Need It).
- Agile iterative practices for rapid delivery.
- Type hints/annotations for all function signatures.
- Structured logging with correlation IDs for observability.

## 3. Validation
- All code outputs must comply with these standards, enforced by the AutoGuardian Agent.
- Non-compliance triggers a REPAIR_PLAN via AutoGuardian → CodeSync or PolishVerify.
- PolishVerify runs lint/format checks and reports violations.

## 4. References
- Official style guide for [DETECTED_LANGUAGE] (fetched via **web_search** at initialization).
- DRY, YAGNI, Agile principles.
- AI-assisted coding best practices.
- All references are dynamically resolved at initialization for whatever language is chosen.
