# MoSCoW Method Standards Document

**Version**: 8.0  
**Prepared by**: Orchestrator Agent  
**Date**: 2026-02-23  
**Pipeline Version**: v8 Adaptive Architecture

## 1. Purpose
Define clear, objective criteria for classifying features using the MoSCoW Method to ensure consistent prioritization across all requirements. Used by RequirementsScribe for classification and AutoGuardian for validation (MoSCoW Validation Gate).

## 2. MoSCoW Overview

**MoSCoW** is a prioritization technique used in business analysis and requirements engineering:
- **M**ust have
- **S**hould have
- **C**ould have
- **W**on't have (this time)

## 3. MUST HAVE Classification

### 3.1 Definition
Features without which the application **cannot function** or deliver its core value proposition.

### 3.2 Classification Criteria
A feature is MUST HAVE if it meets **any** of these criteria:

1. **Core Functionality**: Fundamental to the application's purpose
2. **Legal/Compliance Requirement**: Required by law or regulation
3. **Foundational Dependency**: 10+ other features depend on it
4. **Revenue Critical**: Directly generates or protects revenue
5. **Security Essential**: Without it, system is vulnerable
6. **Data Integrity**: Prevents data loss or corruption

### 3.3 Characteristics
- **Non-negotiable**: Project fails without these
- **Phase 1 priority**: Build first in roadmap
- **High test coverage**: ≥90% coverage required
- **Full documentation**: Must be thoroughly documented
- **No workarounds**: Cannot be temporarily bypassed

## 4. SHOULD HAVE Classification

### 4.1 Definition
Important features that add significant value but the application can function without them in early phases.

### 4.2 Classification Criteria
A feature is SHOULD HAVE if it meets **any** of these criteria:

1. **Significant Value**: Greatly improves user experience
2. **Operational Importance**: Needed for efficient operations but not blocking
3. **Moderate Dependency**: 3-9 other features depend on it
4. **Competitive Feature**: Expected by users based on similar apps
5. **Performance Enhancement**: Significantly improves speed or responsiveness
6. **User Expectation**: Users will notice if missing, but app still usable

### 4.3 Characteristics
- **Important but not critical**: Can be delivered in Phase 2-3
- **Workaround possible**: Manual processes can substitute temporarily
- **High user value**: Users appreciate these features
- **Standard test coverage**: ≥80% coverage required

## 5. COULD HAVE Classification

### 5.1 Definition
Nice-to-have features that improve user experience but are not essential for core functionality.

### 5.2 Classification Criteria
A feature is COULD HAVE if it meets **any** of these criteria:

1. **Minor Enhancement**: Small improvement to UX
2. **Low Dependency**: 0-2 other features depend on it
3. **Niche Use Case**: Serves small subset of users
4. **Cosmetic**: Affects appearance, not functionality
5. **Future-Proofing**: Nice to have for future features
6. **User Delight**: Delights users but they won't miss if absent

### 5.3 Characteristics
- **Optional**: Can be postponed indefinitely
- **Low priority**: Phase 4+ in roadmap
- **Quick wins**: Often easy to implement
- **Flexible testing**: Coverage not critical

## 6. WON'T HAVE Classification

### 6.1 Definition
Features explicitly excluded from the current reconstruction/upgrade phase.

### 6.2 Classification Criteria
A feature is WON'T HAVE if it meets **any** of these criteria:

1. **Not Implemented**: Code exists but is commented out or incomplete
2. **Future Roadmap**: Planned but not built yet
3. **Experimental**: Feature flag disabled, not in production
4. **Out of Scope**: User explicitly excludes from reconstruction
5. **Dead Code**: Exists in codebase but never called

### 6.3 Characteristics
- **Explicitly excluded**: Document reason for exclusion
- **Future consideration**: May be added in later phases
- **No implementation**: Do not include in roadmap

## 7. Classification Decision Tree

```
Is the app unusable without this feature?
├─ YES → MUST HAVE
└─ NO
   └─ Is there a legal/security requirement for this?
      ├─ YES → MUST HAVE
      └─ NO
         └─ Do 10+ other features depend on this?
            ├─ YES → MUST HAVE
            └─ NO
               └─ Would users notice immediately if missing?
                  ├─ YES → SHOULD HAVE
                  └─ NO
                     └─ Is this nice-to-have or cosmetic?
                        ├─ YES → COULD HAVE
                        └─ NO
                           └─ Is this not yet implemented?
                              ├─ YES → WON'T HAVE
                              └─ NO → Re-evaluate with team
```

## 8. Reclassification Rules

### 8.1 When to Upgrade Priority
- Security vulnerability discovered → upgrade to MUST HAVE
- User feedback indicates critical need → upgrade COULD → SHOULD
- Dependency chain changes → re-evaluate based on new dependencies

### 8.2 When to Downgrade Priority
- Feature rarely used → downgrade SHOULD → COULD
- Workaround found → downgrade MUST → SHOULD
- User explicitly requests → downgrade per user preference

### 8.3 User Override
Orchestrator presents classifications to user and allows overrides with justification. AutoGuardian's MoSCoW Validation Gate verifies classifications before build lane starts.

## 9. Roadmap Ordering

### 9.1 Phase Assignment
- **Phase 0**: Infrastructure (always first)
- **Phase 1-2**: MUST HAVE features (dependency-ordered)
- **Phase 3-4**: SHOULD HAVE features (priority-ordered)
- **Phase 5+**: COULD HAVE features (quick wins first)
- **Never**: WON'T HAVE features (excluded)

### 9.2 Within-Phase Ordering
Order by:
1. **Dependencies**: Foundational before dependent
2. **Complexity**: Easy before hard (within same dependency level)
3. **Risk**: Low-risk before high-risk
4. **Integration**: Features that integrate well together in same phase

## 10. Documentation Requirements

For every feature classification, document:
- **Classification**: MUST/SHOULD/COULD/WON'T
- **Reason**: Why this classification was chosen
- **Dependencies**: What it depends on (affects ordering)
- **Dependents**: What depends on it (affects classification)
- **User Override**: If user changed classification, document reason

## 11. Validation
RequirementsScribe provides initial classification; AutoGuardian validates via MoSCoW Validation Gate before build lane starts.

## 12. References
- MoSCoW Method (Dai Clegg, 1994)
- Agile prioritization techniques
- Product management best practices
