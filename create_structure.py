"""Create missing RAGBOT source and configuration placeholders in the current directory."""
from pathlib import Path

# Generated lockfiles and binary assets are not empty-file placeholders.
files = [
    # Root files
    "requirements.txt",
    "pyproject.toml",
    ".python-version",
    ".env",
    ".env.example",
    ".gitignore",
    "README.md",

    # Deployment
    "Dockerfile",
    ".github/workflows/cicd.yaml",

    # Backend
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/demo_context.py",
    "app/aws.py",
    "app/gemini.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",

    # Frontend
    "frontend/index.html",
    "frontend/static/css/styles.css",
    "frontend/static/js/app.js",

    # Document ingestion
    "worker/__init__.py",
    "worker/ingest.py",

    # Database
    "infra/schema.sql",
    "scripts/init_db.py",

    # Tests
    "test.py",
    "test/bedrock_test.py",
    "test/test.py",

    # Documentation
    "docs/1. Complete_Setup_and_Testing_Guide.md",
    "docs/2. Render_PostgreSQL_VSCode_SQLTools_Setup.md",
    "docs/3. Atlas_Implementation_Steps.md",
]


def create_structure():
    created = 0
    for file in files:
        path = Path(file)
        if path.is_file():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=False)
        created += 1

    print(f"Created {created} files. Left {len(files) - created} existing files unchanged.")


if __name__ == "__main__":
    create_structure()
