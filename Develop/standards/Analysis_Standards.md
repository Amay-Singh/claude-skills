# Analysis Standards Document

**Version**: 8.0  
**Prepared by**: Orchestrator Agent  
**Date**: 2026-02-23  
**Pipeline Version**: v8 Adaptive Architecture

## 1. Purpose
Define standards for analyzing existing applications to ensure complete, accurate feature capture and architecture understanding. Used by ArchitectAnalyzer and RequirementsScribe in the Discovery Lane.

## 2. Analysis Depth Levels

### 2.1 Surface Analysis (Quick Scan)
**Duration**: 2-4 hours  
**Use Case**: Initial assessment, feasibility check

**Scope**:
- High-level architecture identification
- Major frameworks and languages
- Primary features only (user-facing)
- Critical external integrations
- Obvious security/performance issues

**Output**:
- Basic feature list (10-20 major features)
- Technology stack summary
- High-level architecture diagram
- Quick recommendations

### 2.2 Standard Analysis (Thorough)
**Duration**: 1-2 days  
**Use Case**: Most reconstruction/modernization projects

**Scope**:
- Complete architecture analysis
- All frameworks, libraries, and dependencies
- All features and sub-features (user-facing + backend)
- All external integrations
- Database schema complete
- Security audit
- Performance assessment
- Code quality metrics

**Output**:
- Complete feature inventory (50-200 features)
- Detailed technology stack
- Complete database schema
- Full external integration map
- Comprehensive recommendations

### 2.3 Deep Analysis (Exhaustive)
**Duration**: 3-7 days  
**Use Case**: Critical applications, complex migrations, regulatory compliance

**Scope**:
- Everything in Standard Analysis, plus:
- Business logic extraction (every rule documented)
- Data flow diagrams
- Security threat modeling
- Performance profiling
- Technical debt quantification
- Line-by-line code review (critical sections)
- Compliance verification (GDPR, HIPAA, etc.)

**Output**:
- Exhaustive documentation
- Business rule catalog
- Security audit report
- Performance optimization plan
- Compliance checklist

## 3. Code Analysis Techniques

### 3.1 Static Analysis
Use static analysis tools appropriate for the language (identify via **web_search**).

### 3.2 Dependency Analysis
Map all dependencies:
- Parse package manifests
- Build dependency tree (direct + transitive)
- Identify peer dependencies
- Check for circular dependencies
- Calculate dependency depth

### 3.3 Architecture Pattern Detection
Look for indicators:
- **MVC**: Separate `models/`, `views/`, `controllers/` directories
- **Microservices**: Multiple independent services with APIs
- **Layered**: Clear separation of presentation, business, data layers
- **Event-Driven**: Message queues, event handlers
- **CQRS**: Separate read/write models
- **Clean Architecture**: Dependency inversion, entities at center

### 3.4 Feature Extraction
Identify features by examining:
- **Routes/URLs**: Each route = potential feature
- **Database models**: Each model = data feature
- **UI components**: Each component = UI feature
- **API endpoints**: Each endpoint = service feature
- **Background jobs**: Each job = automation feature
- **Tests**: Test names often describe features

### 3.5 Business Logic Extraction
Document business rules found in:
- Validation logic (model validators, form validators)
- Calculation methods (pricing, scoring, etc.)
- State machines (status transitions)
- Permission checks (authorization logic)
- Conditional workflows (if/else business decisions)

## 4. Documentation Standards

### 4.1 Consistency
- Use consistent terminology throughout all documents
- Reference the same feature/component by the same name
- Use standard naming conventions

### 4.2 Completeness
Every feature must have:
- Unique ID (e.g., FR-M-001)
- Clear name
- Detailed description
- Dependencies (what it requires)
- Acceptance criteria (how to verify)
- Source files (where it's implemented)

### 4.3 Traceability
Link everything:
- Requirements → Features → Implementation files → Tests
- Features → Dependencies → External services
- User flows → Features → API endpoints
- v7: Requirements → specs/* → P<N>.<M> deliverables → done-evidence

### 4.4 Clarity
Write for developers who didn't write the original code:
- Assume no prior knowledge
- Explain "why" not just "what"
- Document non-obvious business rules
- Provide examples where helpful

## 5. Quality Checks

### 5.1 Completeness Verification
Before finalizing analysis:
- [ ] All routes/URLs documented
- [ ] All database models documented
- [ ] All API endpoints documented
- [ ] All external integrations documented
- [ ] All environment variables documented
- [ ] All configuration files analyzed

### 5.2 Accuracy Verification
- Cross-reference multiple sources (code, tests, docs)
- Verify external integrations are actually used (not just imported)
- Check that documented features actually work (not TODO comments)
- Validate business rules against actual code behavior

### 5.3 Consistency Checks
- All feature IDs unique
- All dependencies exist
- No circular dependencies in roadmap
- MoSCoW classifications consistent with dependencies

## 6. Red Flags to Report

### 6.1 Security Red Flags
- Hardcoded credentials
- Weak password requirements
- SQL injection vulnerabilities
- Missing CSRF protection
- Unencrypted sensitive data
- Deprecated security libraries

### 6.2 Performance Red Flags
- N+1 query patterns
- Missing database indexes
- Synchronous calls to external APIs
- No caching layer
- Large bundle sizes (>500KB)
- Missing pagination

### 6.3 Maintainability Red Flags
- No tests or very low coverage (<30%)
- No documentation
- Extremely complex functions (>100 lines)
- Massive files (>1000 lines)
- Tight coupling between modules
- Copy-pasted code

## 7. Validation
All analysis outputs must be reviewed by Orchestrator before presenting to user.

## 8. References
- IEEE 830 Software Requirements Specification standard
- OWASP Code Review Guide
- Martin Fowler's Refactoring catalog
- Clean Architecture principles
