# Data Model: Textbook Generation

## Entities

### Textbook
**Description**: A structured educational document containing chapters, sections, and learning materials tailored to specific topics and audience

**Fields**:
- `id`: Unique identifier (UUID)
- `title`: Title of the textbook (string)
- `description`: Brief description of the textbook (string, optional)
- `created_at`: Timestamp when textbook was created (datetime)
- `updated_at`: Timestamp when textbook was last modified (datetime)
- `status`: Current status (draft, generating, complete, error)
- `target_audience_level`: Educational level (string: high_school, undergraduate, graduate, etc.)
- `readability_score`: Calculated readability score (float)
- `quality_metrics`: JSON object containing quality metrics (JSON)

**Relationships**:
- Has many: Chapters
- Belongs to: User (optional, for authenticated users)

### Chapter
**Description**: A major section of a textbook containing related content

**Fields**:
- `id`: Unique identifier (UUID)
- `textbook_id`: Reference to parent textbook (foreign key)
- `title`: Title of the chapter (string)
- `position`: Order of the chapter in the textbook (integer)
- `content`: Main content of the chapter (text)
- `learning_objectives`: List of learning objectives for this chapter (JSON)
- `created_at`: Timestamp when chapter was created (datetime)
- `updated_at`: Timestamp when chapter was last modified (datetime)

**Relationships**:
- Belongs to: Textbook
- Has many: Sections

### Section
**Description**: A subsection within a chapter

**Fields**:
- `id`: Unique identifier (UUID)
- `chapter_id`: Reference to parent chapter (foreign key)
- `title`: Title of the section (string)
- `position`: Order of the section in the chapter (integer)
- `content`: Main content of the section (text)
- `created_at`: Timestamp when section was created (datetime)
- `updated_at`: Timestamp when section was last modified (datetime)

**Relationships**:
- Belongs to: Chapter
- Has many: ContentBlocks (optional)

### Topic
**Description**: A subject or concept that forms the basis for content generation within the textbook

**Fields**:
- `id`: Unique identifier (UUID)
- `textbook_id`: Reference to associated textbook (foreign key, optional)
- `name`: Name of the topic (string)
- `description`: Detailed description of the topic (text, optional)
- `difficulty_level`: Difficulty level of this topic (string: basic, intermediate, advanced)
- `created_at`: Timestamp when topic was created (datetime)

**Relationships**:
- Belongs to: Textbook (optional)
- Many-to-many: LearningObjectives

### LearningObjective
**Description**: A specific educational goal that defines what the student should learn from each section

**Fields**:
- `id`: Unique identifier (UUID)
- `text`: The learning objective statement (string)
- `category`: Category of the objective (string: knowledge, comprehension, application, etc.)
- `created_at`: Timestamp when objective was created (datetime)

**Relationships**:
- Many-to-many: Topics

### TargetAudience
**Description**: The intended readership level that determines content complexity and presentation style

**Fields**:
- `id`: Unique identifier (UUID)
- `level`: Educational level (string: elementary, middle_school, high_school, undergraduate, graduate, professional)
- `description`: Detailed description of the audience (text)
- `readability_target`: Target readability score for this audience (float)
- `content_complexity`: Complexity level indicator (string: basic, intermediate, advanced)

**Relationships**:
- Used in: Textbook (as reference)

## Validation Rules

### Textbook Validation
- Title must be 1-200 characters
- Status must be one of: draft, generating, complete, error
- Target audience level must be valid
- Cannot have duplicate chapters with same title in same textbook

### Chapter Validation
- Title must be 1-100 characters
- Position must be positive integer
- Must belong to a valid textbook
- Content must not be empty when status is complete

### Section Validation
- Title must be 1-100 characters
- Position must be positive integer
- Must belong to a valid chapter

### Topic Validation
- Name must be 1-100 characters
- Difficulty level must be one of: basic, intermediate, advanced

## State Transitions

### Textbook States
- `draft` → `generating` (when generation starts)
- `generating` → `complete` (when generation finishes successfully)
- `generating` → `error` (when generation fails)
- `complete` → `generating` (when regeneration requested)

## Indexes
- Textbook.created_at (for chronological queries)
- Textbook.status (for filtering by status)
- Chapter.textbook_id + Chapter.position (for ordered chapter retrieval)
- Section.chapter_id + Section.position (for ordered section retrieval)