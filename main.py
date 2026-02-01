"""Main entry point for the Educational Content Assistant CLI."""

import click
import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from educational_assistant import ContentAssistant
from educational_assistant.exceptions import EducationalAssistantError


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Educational Content Assistant - AI-powered educational content generation."""
    pass


@cli.command()
@click.option("--type", "content_type", required=True, 
              type=click.Choice(["lesson", "quiz", "study-guide", "assignment"]),
              help="Type of content to generate")
@click.option("--subject", required=True, help="Subject area")
@click.option("--topic", required=True, help="Topic to cover")
@click.option("--grade", help="Grade level")
@click.option("--output", "-o", help="Output file path")
def generate(content_type, subject, topic, grade, output):
    """Generate educational content."""
    try:
        assistant = ContentAssistant()
        
        click.echo(f"Generating {content_type} for {subject}: {topic}...")
        
        if content_type == "lesson":
            content = assistant.generate_lesson_plan(
                subject=subject,
                topic=topic,
                grade_level=grade or "Grade 5"
            )
        elif content_type == "quiz":
            content = assistant.create_quiz(topic=topic)
        elif content_type == "study-guide":
            content = assistant.create_study_guide(subject=subject, topic=topic)
        elif content_type == "assignment":
            content = assistant.create_assignment(subject=subject, topic=topic)
        
        # Save to file
        if output:
            content.save(output)
            click.echo(f"✓ Content saved to {output}")
        else:
            # Print to console
            if hasattr(content, 'to_markdown'):
                click.echo(content.to_markdown())
        
        click.echo("✓ Generation complete!")
        
    except EducationalAssistantError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option("--subject", required=True, help="Subject area")
@click.option("--topic", required=True, help="Lesson topic")
@click.option("--grade", required=True, help="Grade level")
@click.option("--output-dir", "-o", default="./output", help="Output directory")
def adapt(subject, topic, grade, output_dir):
    """Adapt a lesson to multiple learning levels (Creative Feature)."""
    try:
        assistant = ContentAssistant()
        
        click.echo(f"Generating adaptive lesson for {subject}: {topic}...")
        
        # Generate base lesson
        lesson = assistant.generate_lesson_plan(
            subject=subject,
            topic=topic,
            grade_level=grade
        )
        
        # Adapt to all levels
        click.echo("Creating differentiated versions...")
        adapted_lessons = assistant.adapt_lesson(lesson, target_level="all")
        
        # Save all versions
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        for level, adapted_lesson in adapted_lessons.items():
            filename = f"{subject}_{topic}_{level}_level.md".replace(" ", "_")
            filepath = output_path / filename
            adapted_lesson.save(str(filepath))
            click.echo(f"✓ Saved {level} level: {filepath}")
        
        click.echo("✓ Adaptive lesson generation complete!")
        
    except EducationalAssistantError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@cli.command()
def test():
    """Test connection to AI provider."""
    try:
        assistant = ContentAssistant()
        
        click.echo("Testing AI provider connection...")
        
        if assistant.test_connection():
            click.echo("✓ Connection successful!")
        else:
            click.echo("✗ Connection failed!", err=True)
            sys.exit(1)
            
    except Exception as e:
        click.echo(f"✗ Error: {e}", err=True)
        sys.exit(1)


@cli.group()
def cache():
    """Cache management commands."""
    pass


@cache.command(name="clear")
def cache_clear():
    """Clear the content cache."""
    try:
        assistant = ContentAssistant()
        assistant.clear_cache()
        click.echo("✓ Cache cleared successfully!")
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    cli()
