# MVC Standards Document

**Version**: 8.0  
**Prepared by**: Orchestrator Agent  
**Date**: 2026-02-23  
**Pipeline Version**: v8 Adaptive Architecture

## 1. Purpose
Define MVC best practices for all agents to ensure modularity, scalability, and maintainability in any application, aligned with 2025 trends (e.g., MVC hybrids with MVP/MVVM for SPA/frontend, micro-frontends).

## 2. Standards

### 2.1 Separation of Concerns
- **Models** — manage data logic: DB schemas, business rules, relationships, validations. No UI or request-handling logic.
- **Views** — handle UI rendering: templates, UI components, API serializers. No business logic.
- **Controllers** — process business logic: API endpoints, request handlers, service orchestration. No direct DB queries (use model methods or service layer).

### 2.2 Modularity
- Each MVC component must be independently testable and reusable.
- Unit-testable models with no side effects.
- Reusable view components with clear interfaces.
- Controllers should delegate to services for complex business logic.

### 2.3 Service Layer (Recommended)
- Add a service layer between controllers and models for complex business logic.
- Services encapsulate multi-model operations, external API calls, and workflow logic.
- Keeps controllers thin and models focused on data.

### 2.4 Scalability
- Design for microservices or modular monoliths using the chosen framework's module/app system.
- 2025 trend: micro-frontends for Views — independent deployable UI modules.
- Use API gateways for service communication.
- Event-driven architecture for cross-service communication.

### 2.5 Hybrid Patterns (2025 Trends)
- Use **web_search** to research the best MVC/MVP/MVVM hybrid pattern for [DETECTED_LANGUAGE] and [TARGET_SPECS].
- Incorporate hybrid patterns where appropriate:
  - **MVVM** for reactive frontends (ViewModel binds to View)
  - **MVC** for server-side backends (Controller handles requests)
  - **MVP** for complex form-based UIs (Presenter mediates between Model and View)
- Choose the hybrid pattern based on the application type, target platform, and framework conventions.

### 2.6 Low Latency
- Optimize controllers with async operations (use the stack's async primitives — research via **web_search**).
- Caching: use appropriate caching solutions for the stack. CDN for static view assets.
- Database connection pooling.
- Lazy loading for related models.

### 2.7 API Design
- RESTful or GraphQL APIs per project needs.
- Consistent URL patterns, status codes, error responses.
- API versioning from the start (e.g., `/api/v1/`).
- Pagination, filtering, and sorting for list endpoints.

## 3. Cross-Layer Rules
- Views must **never** import directly from other app's models — use APIs or shared services.
- Controllers must **never** contain raw SQL — use ORM/query builders.
- Models must **never** import from views or controllers.
- Import-Graph Guard (`prompts/tools/import_guard.py`) enforces these rules.

## 4. Validation
- All MVC-related outputs must comply with these standards, enforced by AutoGuardian.
- Non-compliance triggers REPAIR_PLAN via AutoGuardian.
- Import-Graph Guard detects cross-layer violations automatically.

## 5. References
- MVC, MVP, MVVM discussions (fetched via **web_search** at initialization).
- Official documentation for [DETECTED_LANGUAGE]'s MVC framework.
- 2025 micro-frontends and micro-services architecture patterns.
- All references are dynamically resolved at initialization for whatever stack is chosen.
