# Example: Basic Lesson Plan Generation

from educational_assistant import ContentAssistant

# Initialize the assistant
assistant = ContentAssistant()

# Generate a basic lesson plan
lesson = assistant.generate_lesson_plan(
    subject="Mathematics",
    topic="Introduction to Fractions",
    grade_level="Grade 4",
    duration="45 minutes"
)

# Print the lesson
print(lesson.to_markdown())

# Save to file
lesson.save("fractions_lesson.md")

print("\n✓ Lesson plan generated and saved!")
