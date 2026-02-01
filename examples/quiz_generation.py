# Example: Generating a Quiz

from educational_assistant import ContentAssistant

# Initialize
assistant = ContentAssistant()

# Generate a quiz
quiz = assistant.create_quiz(
    topic="American Revolution",
    question_types=["multiple_choice", "true_false", "short_answer"],
    num_questions=10,
    difficulty="intermediate"
)

# Print the quiz
print(quiz.to_markdown())

# Save quiz and answer key
quiz.save("american_revolution_quiz.md")

# Save answer key separately
with open("american_revolution_answer_key.md", 'w') as f:
    f.write(quiz.get_answer_key())

print("\n✓ Quiz and answer key generated!")
