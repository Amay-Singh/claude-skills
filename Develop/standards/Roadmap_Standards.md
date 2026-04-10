# Roadmap Generation Standards Document

**Version**: 8.0  
**Prepared by**: Orchestrator Agent  
**Date**: 2026-02-23  
**Pipeline Version**: v8 Adaptive Architecture

## 1. Purpose
Define standards for creating implementation roadmaps that progress from easy to complex while ensuring complete integration at each stage. Used by RequirementsScribe for plan generation and AutoGuardian for Roadmap Validation Gate.

## 2. Roadmap Principles

### 2.1 Dependency-First Ordering
**Rule**: Features that other features depend on must be built first.

**Implementation**:
- Build dependency graph during analysis
- Topological sort to determine valid ordering
- Features with zero dependencies can be built first

### 2.2 Easy-to-Complex Progression
**Rule**: Within each dependency level, order features by complexity (simple → complex).

**Complexity Factors**:
1. Lines of code
2. Number of dependencies
3. Integration points (external services)
4. Business logic complexity
5. Testing requirements

### 2.3 Complete Integration
**Rule**: Each phase must be fully integrated and tested before the next phase begins.

**Phase Gate Checklist**:
- [ ] All planned features implemented
- [ ] All tests passing (≥80% coverage)
- [ ] Integration tests cover cross-feature workflows
- [ ] Security scan passed
- [ ] Performance benchmarks met
- [ ] Staging deployment successful
- [ ] Documentation complete

### 2.4 Parallel Work Streams
**Rule**: Identify features that can be built simultaneously.

**Criteria for Parallel Work**:
- No shared dependencies
- Different team members can work independently
- Merge conflicts unlikely (different files)
- Separate testing concerns

## 3. Roadmap Structure

### 3.1 Phase 0: Infrastructure (Always First)
**Standard Tasks**: VCS setup, dev environment, database, CI/CD, deployment infra, secrets management, monitoring, docs.
**Duration**: 3-5 days (1 week max)
**Acceptance**: "Hello World" deployed to staging with monitoring operational.

### 3.2 Phase 1: Core Foundation
Authentication (if applicable), core data models, basic CRUD APIs, database migrations.

### 3.3 Phase 2+: Feature Implementation
Group by MoSCoW → order by dependencies → order by complexity → identify parallel opportunities.
**Phase Size**: 5-15 features per phase (1-2 weeks of work).

## 4. Phase Sizing Guidelines

- **Small Phase** (5-7 days): 3-5 features, single focus area
- **Medium Phase** (10-14 days): 5-10 features, related feature group
- **Large Phase** (15-21 days): 10-15 features, major system component
- **Very Large Phase** (3-6 weeks): **Avoid** — break into smaller phases

## 5. Duration Estimation

### 5.1 Complexity-Based
- **Low** (Simple CRUD): 1.5-2.5 days/feature
- **Medium** (Business logic, external APIs): 3-6 days/feature
- **High** (Complex workflows, multiple integrations): 7-15 days/feature
- **Very High** (Payment systems, real-time): 2-6 weeks/feature

### 5.2 Adjustment Factors
- **1.2x**: New technology stack
- **1.5x**: Poor code quality
- **0.8x**: Excellent test coverage
- **1.3x**: Complex external dependencies
- **0.9x**: Clear requirements

### 5.3 Buffer
- **+20%**: Well-understood features
- **+30%**: Moderate uncertainty
- **+50%**: High uncertainty or complex integrations

## 6. Integration Testing Strategy

### 6.1 Per-Phase Integration Tests
Each phase must have integration tests verifying:
- Cross-feature workflows end-to-end
- Database transactions consistent
- External API integrations functional
- Error handling across feature boundaries
- Performance under realistic load

### 6.2 Regression Testing
After each phase: re-run all previous phases' integration tests.

## 7. Risk Management

### 7.1 High-Risk Features
Identify features with technical/integration/business/performance risk.
**Mitigation**: Proof-of-concept early, schedule earlier, extra buffer, experienced developers.

### 7.2 Dependency Risk
**Mitigation**: Critical path first, mock implementations for parallel work, feature flags.

## 8. Roadmap Documentation Format

Each phase requires:
```markdown
## Phase N: [Phase Name]
**Duration**: X-Y days
**Dependencies**: Phase M, Phase L
**MoSCoW Category**: MUST HAVE / SHOULD HAVE / COULD HAVE
**Complexity**: Low / Medium / High / Very High
**Risk Level**: Low / Medium / High

### Features Implemented:
- FR-M-001: Feature Name
[Complete list]

### Tasks:
1. [Specific implementation task]
[Numbered list]

### Acceptance Criteria:
- [ ] [Specific, testable criterion]

### Integration Test:
[End-to-end test description]
```

## 9. Validation Rules

Before finalizing roadmap, verify:
- [ ] Phase 0 (Infrastructure) is first
- [ ] All dependencies are satisfied
- [ ] Phases progress from easy to complex
- [ ] Each phase has clear acceptance criteria
- [ ] Phase sizes are reasonable (≤3 weeks each)
- [ ] Integration tests defined for each phase
- [ ] Parallel opportunities identified
- [ ] High-risk features have mitigation plans
- [ ] Total timeline is realistic
- [ ] All MUST HAVE features are in roadmap
- [ ] SHOULD HAVE and COULD HAVE are appropriately phased

AutoGuardian's Roadmap Validation Gate enforces these rules before the build lane starts.

## 10. References
- Agile software development practices
- Critical path method (CPM)
- Program Evaluation and Review Technique (PERT)
- Dependency management best practices
