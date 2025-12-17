---
description: "Task list for textbook generation feature implementation"
---

# Tasks: Textbook Generation

**Input**: Design documents from `/specs/1-textbook-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- **Backend**: `backend/src/`, `backend/tests/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in backend/
- [x] T002 Initialize Python 3.11 project with FastAPI, OpenAI, WeasyPrint, ebooklib dependencies in backend/
- [x] T003 [P] Configure linting and formatting tools (black, flake8, mypy) in backend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup SQLite database schema and migrations framework in backend/src/database/
- [x] T005 [P] Implement configuration management with environment variables in backend/src/config/
- [x] T006 [P] Setup API routing and middleware structure in backend/src/api/
- [x] T007 Create base models/entities that all stories depend on in backend/src/models/
- [x] T008 Configure error handling and logging infrastructure in backend/src/utils/
- [x] T009 Setup content validation service framework in backend/src/services/
- [x] T010 [P] Configure LLM service integration (OpenAI/Anthropic) in backend/src/services/llm_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Generate Custom Textbook from Topics (Priority: P1) 🎯 MVP

**Goal**: Allow users to input topics and generate a structured textbook with chapters and sections

**Independent Test**: Can provide a list of topics and generate a complete textbook with proper chapter organization

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T011 [P] [US1] Contract test for textbook generation endpoint in backend/tests/contract/test_textbook_generation.py
- [ ] T012 [P] [US1] Integration test for complete textbook generation flow in backend/tests/integration/test_textbook_generation.py

### Implementation for User Story 1

- [x] T013 [P] [US1] Create Textbook model in backend/src/models/textbook.py
- [x] T014 [P] [US1] Create Chapter model in backend/src/models/chapter.py
- [x] T015 [P] [US1] Create Topic model in backend/src/models/topic.py
- [x] T016 [P] [US1] Create LearningObjective model in backend/src/models/learning_objective.py
- [x] T017 [P] [US1] Create TargetAudience model in backend/src/models/target_audience.py
- [x] T018 [US1] Implement TextbookGenerationService in backend/src/services/textbook_generation.py
- [x] T019 [US1] Implement ContentGenerationService in backend/src/services/content_generation.py
- [x] T020 [US1] Implement ContentValidationService in backend/src/services/content_validation.py
- [x] T021 [US1] Implement textbook generation endpoint in backend/src/api/textbook_generation.py
- [x] T022 [US1] Add validation and error handling for textbook generation
- [x] T023 [US1] Add logging for textbook generation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Customize Textbook Structure and Content (Priority: P2)

**Goal**: Allow users to modify generated textbooks by editing chapters, adding/removing sections, and adjusting content

**Independent Test**: Can modify an existing generated textbook and verify changes are preserved in the output

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US2] Contract test for textbook customization endpoint in backend/tests/contract/test_customization.py
- [ ] T025 [P] [US2] Integration test for textbook customization flow in backend/tests/integration/test_customization.py

### Implementation for User Story 2

- [x] T026 [P] [US2] Create Section model in backend/src/models/section.py
- [x] T027 [US2] Implement TextbookCustomizationService in backend/src/services/customization.py
- [x] T028 [US2] Implement chapter modification endpoint in backend/src/api/customization.py
- [x] T029 [US2] Implement section modification endpoint in backend/src/api/customization.py
- [x] T030 [US2] Add validation and error handling for customization
- [x] T031 [US2] Integrate with User Story 1 components for textbook modification

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Export Textbook in Multiple Formats (Priority: P3)

**Goal**: Enable users to export textbooks in PDF, ePub, and HTML formats

**Independent Test**: Can generate a textbook and successfully export it in the desired format

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T032 [P] [US3] Contract test for textbook export endpoint in backend/tests/contract/test_export.py
- [ ] T033 [P] [US3] Integration test for textbook export flow in backend/tests/integration/test_export.py

### Implementation for User Story 3

- [x] T034 [P] [US3] Implement PDFExportService using WeasyPrint in backend/src/services/pdf_export.py
- [x] T035 [P] [US3] Implement ePubExportService using ebooklib in backend/src/services/epub_export.py
- [x] T036 [P] [US3] Implement HTMLExportService in backend/src/services/html_export.py
- [x] T037 [US3] Implement export endpoint with format selection in backend/src/api/export.py
- [x] T038 [US3] Add export validation and error handling
- [x] T039 [US3] Integrate with User Story 1 components for export functionality

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T040 [P] Documentation updates in docs/
- [ ] T041 Code cleanup and refactoring
- [ ] T042 Performance optimization across all stories
- [ ] T043 [P] Additional unit tests in backend/tests/unit/
- [ ] T044 Security hardening for content generation and export
- [ ] T045 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for textbook generation endpoint in backend/tests/contract/test_textbook_generation.py"
Task: "Integration test for complete textbook generation flow in backend/tests/integration/test_textbook_generation.py"

# Launch all models for User Story 1 together:
Task: "Create Textbook model in backend/src/models/textbook.py"
Task: "Create Chapter model in backend/src/models/chapter.py"
Task: "Create Topic model in backend/src/models/topic.py"
Task: "Create LearningObjective model in backend/src/models/learning_objective.py"
Task: "Create TargetAudience model in backend/src/models/target_audience.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence