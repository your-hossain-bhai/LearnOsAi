# API Reference

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

All endpoints (except `/auth/*`) require JWT token:

```
Authorization: Bearer {token}
```

## Endpoints

### Authentication

#### Register User
```
POST /auth/register

Request:
{
  "name": "Rahim Hossain",
  "email": "rahim@student.ai",
  "password": "securepass123",
  "role": "student",
  "language_pref": "bn"
}

Response:
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "name": "Rahim Hossain",
    "email": "rahim@student.ai",
    "role": "student",
    "language_pref": "bn",
    "is_active": true,
    "created_at": "2025-01-15T10:30:00Z"
  }
}
```

#### Login
```
POST /auth/login

Request:
{
  "email": "rahim@student.ai",
  "password": "securepass123"
}

Response: (same as register)
```

#### Get Current User
```
GET /auth/me

Response:
{
  "id": 1,
  "name": "Rahim Hossain",
  "email": "rahim@student.ai",
  "role": "student",
  "language_pref": "bn",
  "is_active": true,
  "created_at": "2025-01-15T10:30:00Z"
}
```

### Student Profiles

#### Get Student Profile
```
GET /profiles/student

Response:
{
  "id": 1,
  "user_id": 1,
  "grade_level": 9,
  "target_exam": "JSC",
  "learning_speed": "medium",
  "preferred_language": "bn"
}
```

#### Update Student Profile
```
PUT /profiles/student

Request:
{
  "grade_level": 10,
  "target_exam": "SSC",
  "learning_speed": "fast",
  "preferred_language": "bn"
}

Response: (updated profile)
```

### Lessons

#### List Lessons
```
GET /lessons?subject_id=1&bloom_level=understand

Response:
[
  {
    "id": 1,
    "subject_id": 1,
    "title": "Basic Algebra",
    "title_bn": "বীজগণিত পরিচিতি",
    "description": "Introduction to variables and equations",
    "bloom_level": "understand",
    "difficulty": 1,
    "estimated_duration_min": 30,
    "created_at": "2025-01-15T10:30:00Z"
  }
]
```

#### Get Single Lesson
```
GET /lessons/1

Response: (lesson object)
```

#### Get Next Recommended Lesson
```
GET /lessons/next?subject_id=1

Response: (recommended lesson object)
```

### Assessments

#### Create Assessment (Teacher Only)
```
POST /assessments

Request:
{
  "student_id": 1,
  "subject_id": 1,
  "lesson_id": 1,
  "assessment_type": "practice",
  "due_date": "2025-01-20T23:59:59Z"
}

Response:
{
  "id": 1,
  "student_id": 1,
  "subject_id": 1,
  "lesson_id": 1,
  "assessment_type": "practice",
  "status": "pending",
  "assigned_at": "2025-01-15T10:30:00Z"
}
```

#### Submit Attempt
```
POST /assessments/1/attempts

Request:
{
  "assessment_id": 1,
  "score": 85.5,
  "time_taken_sec": 1800,
  "response_metadata": {
    "mistakes": ["Q2", "Q5"],
    "time_per_question": 90
  }
}

Response:
{
  "id": 1,
  "assessment_id": 1,
  "student_id": 1,
  "score": 85.5,
  "max_score": 100.0,
  "time_taken_sec": 1800,
  "completed_at": "2025-01-15T10:30:00Z"
}
```

#### Get Assessment Attempts
```
GET /assessments/1/attempts

Response:
[
  {attempt objects}
]
```

### Tutor Chat

#### Send Message to Tutor
```
POST /tutor/chat

Request:
{
  "message": "এলজেবরা কী?",
  "subject_id": 1,
  "language": "bn"
}

Response:
{
  "id": 1,
  "student_id": 1,
  "role": "assistant",
  "content": "এলজেবরা হল গণিতের একটি শাখা যেখানে...",
  "language": "bn",
  "created_at": "2025-01-15T10:30:00Z"
}
```

#### Get Chat History
```
GET /tutor/chat-history?subject_id=1&limit=20

Response:
{
  "messages": [
    {message objects}
  ],
  "context": "Chat history loaded",
  "suggested_next_action": "Try a practice question"
}
```

#### Clear Chat History
```
POST /tutor/clear-history

Response:
{
  "cleared": 42
}
```

### Analytics

#### Get Student Analytics
```
GET /analytics/student/1

Response:
{
  "student_id": 1,
  "metrics": {
    "mastery_by_subject": {
      "subject_1": 0.75,
      "subject_2": 0.60
    },
    "bloom_progression": ["understand", "apply"],
    "weekly_improvement": 5.0,
    "total_attempts": 25,
    "average_score": 75.5,
    "time_spent_min": 1250,
    "engagement_score": 0.82,
    "dropout_risk": 0.15,
    "predicted_next_score": 78.0
  },
  "weak_topics": ["Quadratic equations"],
  "strong_topics": ["Basic algebra"],
  "recommendations": [
    "Great engagement! Keep up the momentum!"
  ]
}
```

#### Get Analytics Summary
```
GET /analytics/summary

Response:
{
  "overall_mastery": 0.68,
  "recent_average": 76.5,
  "engagement_score": 0.82,
  "subjects_studied": 4,
  "total_attempts": 25
}
```

#### Get Class Analytics (Teacher Only)
```
GET /analytics/class

Response:
[
  {
    "subject": "Math",
    "avg_mastery": 0.65,
    "weak_topics": ["Algebra", "Geometry"],
    "student_count": 25
  }
]
```

### Teacher Tools

#### Generate Lesson Plan
```
POST /teacher/lesson-plan

Request:
{
  "grade_level": 9,
  "subject": "Mathematics",
  "topic": "Quadratic Equations",
  "duration_min": 45,
  "target_bloom_level": "apply"
}

Response:
{
  "title": "Quadratic Equations",
  "objectives": [
    "Understand quadratic equation structure",
    "Apply solving methods",
    "Analyze real-world applications"
  ],
  "activities": [
    {
      "name": "Introduction Discussion",
      "duration_min": 10,
      "description": "Discuss when we need quadratic equations"
    }
  ],
  "homework": [
    "Solve 10 practice problems",
    "Write about one application"
  ],
  "resources": ["Textbook Chapter 5", "Online calculator"],
  "bloom_levels_covered": ["understand", "apply", "analyze"]
}
```

#### Generate Quiz
```
POST /teacher/quiz

Request:
{
  "subject_id": 1,
  "topic": "Photosynthesis",
  "num_questions": 10,
  "bloom_levels": ["understand", "apply"],
  "language": "en"
}

Response:
{
  "title": "Quiz: Photosynthesis",
  "questions": [
    {
      "question": "What is the main product of photosynthesis?",
      "options": ["Glucose", "Carbon dioxide", "Water", "Oxygen"],
      "correct_answer": "Glucose",
      "explanation": "Glucose is used by the plant for energy",
      "bloom_level": "understand"
    }
  ],
  "duration_min": 30
}
```

#### Get Class Analytics
```
GET /teacher/class-analytics

Response:
{
  "total_students": 25,
  "avg_mastery": 0.65,
  "weak_topics": ["Quadratic equations", "Photosynthesis"],
  "dropout_risk_students": 5,
  "week_engagement": 0.75
}
```

### Offline Sync

#### Sync Offline Data
```
POST /offline-sync/batch

Request:
{
  "attempts": [
    {
      "assessment_id": 1,
      "score": 80.0,
      "time_taken_sec": 1800,
      "response_metadata": {},
      "completed_at": "2025-01-15T10:30:00Z"
    }
  ],
  "profile_updates": {}
}

Response:
{
  "synced_count": 1,
  "errors": [],
  "updated_learning_state": {
    "id": 1,
    "student_id": 1,
    "subject_id": 1,
    "mastery_level": 0.80,
    "current_bloom_level": "understand",
    "difficulty_offset": 0,
    "total_attempts": 10
  }
}
```

#### Get Sync Status
```
GET /offline-sync/status

Response:
{
  "online": true,
  "pending_syncs": 0,
  "last_sync": "2025-01-15T10:30:00Z"
}
```

## Status Codes

- `200 OK` - Success
- `201 Created` - Resource created
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Missing/invalid token
- `403 Forbidden` - Access denied
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Error Response Format

```json
{
  "detail": "Error message",
  "status_code": 400
}
```

## Rate Limiting

Currently unlimited. Production should implement:
- 100 requests/minute per user
- 1000 requests/minute per IP

## Pagination

List endpoints support pagination:

```
GET /lessons?page=1&limit=20

Response:
{
  "items": [...],
  "total": 100,
  "page": 1,
  "limit": 20,
  "pages": 5
}
```

## Filtering

Query parameters for filtering:

```
GET /lessons?subject_id=1&bloom_level=understand&difficulty_gte=2
```

## Sorting

```
GET /assessments?sort_by=created_at&sort_order=desc
```

## Documentation

Interactive documentation available at:
- Swagger UI: `/docs`
- ReDoc: `/redoc`
- OpenAPI Schema: `/openapi.json`
