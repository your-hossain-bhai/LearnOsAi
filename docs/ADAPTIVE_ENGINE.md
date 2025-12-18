# Adaptive Learning Engine

## Overview

The Adaptive Learning Engine personalizes the educational experience by:
1. Tracking student mastery across subjects
2. Adjusting content difficulty based on performance
3. Progressing through Bloom's taxonomy levels
4. Identifying weak areas for targeted intervention

## Core Concepts

### Bloom's Taxonomy Levels

Educational framework with six cognitive levels:

```
Level 1: Remember      (Recall facts)
  ↓
Level 2: Understand    (Grasp concepts)
  ↓
Level 3: Apply         (Use knowledge)
  ↓
Level 4: Analyze       (Break down info)
  ↓
Level 5: Evaluate      (Judge quality)
  ↓
Level 6: Create        (Build new understanding)
```

Each level requires more cognitive effort and builds on previous levels.

### Learning State

Tracks student progress per subject:

```python
LearningState = {
    "student_id": 42,
    "subject_id": 1,          # Math
    "mastery_level": 0.75,    # 0-1 scale
    "current_bloom_level": "apply",
    "difficulty_offset": 1,   # -5 to +5
    "total_attempts": 15,
    "total_score": 1087.5,
    "error_patterns": {       # Patterns of mistakes
        "algebraic_mistakes": 3,
        "calculation_errors": 2
    }
}
```

### Mastery Level

Simple calculation based on performance:

```
mastery = total_score / (total_attempts × 100)

Example:
- 15 attempts
- Total score: 1087.5
- mastery = 1087.5 / (15 × 100) = 0.725

Interpretation:
- 0.0-0.3: Novice (< 30% average)
- 0.3-0.6: Developing (30-60% average)
- 0.6-0.8: Proficient (60-80% average)
- 0.8-1.0: Advanced (80%+ average)
```

## Progression Rules

### Advancing to Next Level

Student advances from current Bloom level when:

1. **Score Threshold**: Last 3 attempts average ≥ 80%
2. **Consistency**: No single attempt below 70%
3. **Attempts**: Minimum 3 attempts at current level

```python
def should_advance(recent_attempts):
    if len(recent_attempts) < 3:
        return False
    
    avg_score = mean([a.score for a in recent_attempts])
    min_score = min([a.score for a in recent_attempts])
    
    return avg_score >= 80 and min_score >= 70
```

### Regression to Previous Level

Student regresses when:

1. **Low Score**: Last 3 attempts average < 50%
2. **Repeated Failures**: 2+ attempts below 40%
3. **Engagement Drop**: No attempts for 7+ days

```python
def should_regress(recent_attempts):
    if len(recent_attempts) < 3:
        return False
    
    avg_score = mean([a.score for a in recent_attempts])
    low_scores = sum(1 for a in recent_attempts if a.score < 40)
    
    return avg_score < 50 or low_scores >= 2
```

## Difficulty Offset

Adjusts lesson difficulty based on performance:

```
Base difficulty + offset = adjusted difficulty

Offset Values:
- -5: Very Easy (student struggling)
- -3: Easy
- 0:  Normal
- +3: Hard (student excelling)
- +5: Very Hard (advanced)

Example:
Lesson difficulty: 3
Student offset: +2
Adjusted difficulty: 5 (harder lessons)
```

## Next Lesson Selection

Algorithm for recommending next lesson:

```python
async def get_next_lesson(student_id, subject_id):
    # 1. Get learning state
    state = await get_learning_state(student_id, subject_id)
    
    # 2. Determine target Bloom level
    target_bloom = state.current_bloom_level
    
    # 3. Find lessons at target level
    lessons = await find_lessons(
        subject_id=subject_id,
        bloom_level=target_bloom,
        difficulty_range=[
            state.difficulty_offset - 1,
            state.difficulty_offset + 2
        ]
    )
    
    # 4. Prefer not yet attempted
    new_lessons = [l for l in lessons if not attempted(student, l)]
    
    if new_lessons:
        return new_lessons[0]  # Unseen lesson
    
    # 5. Fallback: retry at adjusted difficulty
    return lessons[0] if lessons else None
```

## Error Pattern Tracking

Identify and track repeated mistakes:

```python
response_metadata = {
    "mistakes": [
        {
            "question_id": "Q2",
            "mistake_type": "algebraic_substitution",
            "error": "Forgot to distribute negative sign"
        },
        {
            "question_id": "Q5",
            "mistake_type": "calculation_error",
            "error": "Arithmetic mistake: 3×5 = 16"
        }
    ]
}

# Update learning state
state.error_patterns = {
    "algebraic_substitution": 3,  # Appeared 3 times
    "calculation_error": 5,        # Appeared 5 times
    "conceptual_misunderstanding": 1
}

# Recommendation: Focus on algebraic concepts
```

## Engagement Metrics

### Engagement Score

Calculate how actively student is learning:

```python
engagement = (
    (attempts_this_week / 10) * 0.5 +       # Attempt frequency
    (days_active / 7) * 0.3 +                # Days with activity
    (avg_time_on_task / 30_min) * 0.2       # Time commitment
)

Scale: 0-1
- 0.0-0.2: Very Low (at risk)
- 0.2-0.5: Low (needs encouragement)
- 0.5-0.8: Healthy (on track)
- 0.8-1.0: High (very engaged)
```

### Dropout Risk

Predict likelihood of student abandoning course:

```python
risk_factors = {
    "low_mastery": mastery_level < 0.4,      # +0.3
    "high_failure_rate": pass_rate < 0.5,    # +0.3
    "low_engagement": engagement < 0.2,       # +0.4
    "recent_inactivity": days_since_attempt > 7  # +0.3
}

dropout_risk = sum(risk_factors.values()) / 4
# 0.0-0.3: Low risk
# 0.3-0.6: Medium risk
# 0.6-1.0: High risk
```

## Weak Topic Identification

Find areas needing improvement:

```python
async def get_weak_topics(student_id, weeks=4):
    attempts = await get_attempts(student_id, past_weeks=weeks)
    
    subject_scores = {}
    for attempt in attempts:
        subject = attempt.assessment.subject
        if subject not in subject_scores:
            subject_scores[subject] = []
        subject_scores[subject].append(attempt.score)
    
    weak_topics = []
    for subject, scores in subject_scores.items():
        avg_score = mean(scores)
        if avg_score < 70:  # Below 70% is weak
            weak_topics.append({
                "subject": subject.name,
                "avg_score": avg_score,
                "attempts": len(scores)
            })
    
    return weak_topics
```

## Performance Trajectory

Track improvement over time:

```python
def calculate_weekly_improvement(student_id, subject_id):
    # Get attempts from last 2 weeks
    week1_attempts = get_attempts(
        student_id,
        subject_id,
        start=datetime.now() - timedelta(days=14),
        end=datetime.now() - timedelta(days=7)
    )
    
    week2_attempts = get_attempts(
        student_id,
        subject_id,
        start=datetime.now() - timedelta(days=7),
        end=datetime.now()
    )
    
    week1_avg = mean([a.score for a in week1_attempts])
    week2_avg = mean([a.score for a in week2_attempts])
    
    improvement = week2_avg - week1_avg
    
    return {
        "previous_week": week1_avg,
        "current_week": week2_avg,
        "improvement": improvement,
        "trend": "improving" if improvement > 0 else "declining"
    }
```

## Personalization Rules

### Language Preference

```python
if student.language_pref == "bn":
    # Serve all content in Bangla
    # Tutor responds in Bangla
    # Examples use Bangladeshi context
else:
    # English with optional Bangla support
    # Bilingual lessons available
```

### Learning Speed

```python
learning_speed_config = {
    "slow": {
        "bloom_threshold": 85,      # Higher threshold for progression
        "lesson_difficulty": -2,    # Easier content
        "review_frequency": 3,      # More review
        "time_between_levels": 2_weeks
    },
    "medium": {
        "bloom_threshold": 80,
        "lesson_difficulty": 0,
        "review_frequency": 2,
        "time_between_levels": 1_week
    },
    "fast": {
        "bloom_threshold": 75,      # Lower threshold
        "lesson_difficulty": +2,    # Harder content
        "review_frequency": 1,
        "time_between_levels": 3_days
    }
}

config = learning_speed_config[student.learning_speed]
```

### Grade Level

```python
grade_level_config = {
    8: {
        "starting_bloom": "understand",
        "max_bloom": "analyze",
        "avg_difficulty": 2
    },
    9: {
        "starting_bloom": "understand",
        "max_bloom": "evaluate",
        "avg_difficulty": 3
    },
    10: {
        "starting_bloom": "apply",
        "max_bloom": "create",
        "avg_difficulty": 4
    }
}
```

## Recommendations Engine

Generate personalized study recommendations:

```python
async def generate_recommendations(student_id):
    recommendations = []
    
    # Check engagement
    engagement = await calculate_engagement_score(student_id)
    if engagement < 0.3:
        recommendations.append({
            "priority": "high",
            "type": "engagement",
            "message": "আপনি গত সপ্তাহে কম সক্রিয় ছিলেন। আজ একটি পাঠ নিয়ে দেখুন!",
            "action": "start_lesson"
        })
    
    # Check weak areas
    weak_topics = await get_weak_topics(student_id)
    if weak_topics:
        recommendations.append({
            "priority": "high",
            "type": "weakness",
            "message": f"{weak_topics[0]['subject']} এ আরও অনুশীলন করুন",
            "action": f"focus_subject:{weak_topics[0]['id']}"
        })
    
    # Check mastery progress
    states = await get_learning_states(student_id)
    ready_to_advance = [
        s for s in states
        if should_advance(s) and s.current_bloom_level != "create"
    ]
    if ready_to_advance:
        recommendations.append({
            "priority": "medium",
            "type": "progression",
            "message": "আপনি পরবর্তী স্তরের জন্য প্রস্তুত!",
            "action": "advance_bloom"
        })
    
    return recommendations
```

## Metrics Dashboard

Student sees their adaptive learning progress:

```python
dashboard_data = {
    "overall_mastery": 0.72,
    "bloom_progression": {
        "math": "apply",
        "science": "understand",
        "english": "analyze"
    },
    "engagement": {
        "score": 0.78,
        "week_attempts": 12,
        "streak_days": 5
    },
    "weak_areas": [
        {
            "subject": "Algebra",
            "avg_score": 65,
            "recommended_action": "Review basic equations"
        }
    ],
    "strong_areas": [
        "Geometry",
        "Biology",
        "English Literature"
    ],
    "next_milestone": "Advance to 'Evaluate' level in Math"
}
```

## Configuration

Customize adaptive behavior:

```python
ADAPTIVE_CONFIG = {
    # Bloom progression
    "BLOOM_SCORE_THRESHOLD": 80,          # Score needed to advance
    "RECENT_ATTEMPTS_WINDOW": 3,          # Attempts to consider
    
    # Difficulty
    "MIN_DIFFICULTY_OFFSET": -5,
    "MAX_DIFFICULTY_OFFSET": 5,
    
    # Engagement
    "ENGAGEMENT_LOW_THRESHOLD": 0.3,
    "INACTIVITY_DAYS": 7,
    
    # Mastery
    "MASTERY_EXPERT": 0.8,
    "MASTERY_PROFICIENT": 0.6,
    "MASTERY_DEVELOPING": 0.3,
    
    # Time windows
    "ANALYTICS_WINDOW_DAYS": 30,
    "RECENT_ACTIVITY_DAYS": 7,
}
```

## Future Enhancements

1. **Reinforcement Learning**
   - Train model on student interaction data
   - Optimize difficulty for engagement
   - Personalize review schedules

2. **Knowledge Graph**
   - Model concept dependencies
   - Identify prerequisite gaps
   - Suggest foundational review

3. **Spaced Repetition**
   - Optimal timing for review
   - Forgetting curve integration
   - Personalized study schedules

4. **Collaborative Filtering**
   - Learn from similar students
   - Peer comparison (anonymous)
   - Social learning paths

5. **Real-time Adaptation**
   - Adjust difficulty within lesson
   - Skip known content
   - Extend on areas of interest
