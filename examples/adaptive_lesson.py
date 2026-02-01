# Example: Using the Smart Lesson Adaptation Engine (Creative Feature)

from educational_assistant import ContentAssistant

# Initialize the assistant
assistant = ContentAssistant()

# Generate a base lesson
print("Generating base lesson...")
lesson = assistant.generate_lesson_plan(
    subject="Science",
    topic="Photosynthesis",
    grade_level="Grade 7",
    duration="60 minutes"
)

# Adapt the lesson to all learning levels
print("\nAdapting lesson to multiple levels...")
adapted_lessons = assistant.adapt_lesson(lesson, target_level="all")

# Save each version
print("\nSaving adapted lessons...")
for level, adapted_lesson in adapted_lessons.items():
    filename = f"photosynthesis_{level}_level.md"
    adapted_lesson.save(filename)
    print(f"✓ Saved {level} level: {filename}")

# Display one example
print("\n" + "="*60)
print("BELOW GRADE LEVEL VERSION (with extra support):")
print("="*60)
print(adapted_lessons["below"].to_markdown())

print("\n✓ Adaptive lesson generation complete!")
print("This demonstrates the Smart Lesson Adaptation Engine - our creative feature!")
