# Contributing

Thanks for your interest in improving the News Article Text Analyzer. This guide explains how to set up the project, make changes, and submit them for review.

## Getting Started

1. Fork the repository and clone your fork:

   ```bash
   git clone https://github.com/your-username/news-article-analyzer.git
   cd news-article-analyzer
   ```

2. Install dependencies, including the development tools:

   ```bash
   pipenv install --dev
   ```

3. Run the test suite to confirm everything works before you change anything:

   ```bash
   pipenv run pytest
   ```

## Making Changes

1. Create a branch from `main` with a short, descriptive name:

   ```bash
   git checkout -b add-stop-word-filter
   ```

2. Keep each change focused. A bug fix, a new feature, and a documentation update should be separate branches and pull requests.

3. Follow the existing code style:
   - Use four spaces for indentation.
   - Give functions a docstring that describes the input and return value.
   - Keep the analysis functions pure: they take a string and return a result, with no printing or input prompts. Put user interaction in `main()` and its helpers.

4. Add or update tests in `tests/test_pythonAssessment.py` for any behavior you add or change.

5. Update `README.md` if you add a feature, change a function's signature, or change how the program is used.

## Running Tests

Run the full suite before opening a pull request:

```bash
pipenv run pytest
```

All tests must pass. The GitHub Actions workflow runs the same command on every pull request, so a failing test will block the merge.

## Commit Messages

Write commit messages in the imperative mood and keep the first line under 72 characters:

```
Add stop-word filter to most common word search

Exclude common English words such as "the" and "a" when
identifying the most common word in the article.
```

## Submitting a Pull Request

1. Push your branch to your fork:

   ```bash
   git push origin add-stop-word-filter
   ```

2. Open a pull request against `main` on the original repository.

3. In the description, explain:
   - What the change does and why it is needed.
   - How you tested it.
   - Any limitations or follow-up work.

4. Respond to review comments by pushing new commits to the same branch.

## Reporting Bugs

Open an issue and include:

- The steps to reproduce the problem.
- The text you analyzed, or a short example that triggers it.
- What you expected to happen and what happened instead.
- Your Python version and operating system.

## Suggesting Features

Open an issue describing the problem you want to solve, not only the solution you have in mind. Maintainers can then discuss the best approach before any code is written.

## Code of Conduct

Be respectful and constructive in all discussions, issues, and reviews. Assume good intent, and focus feedback on the code rather than the person who wrote it.

## License

By contributing, you agree that your contributions will be licensed under the MIT License in `LICENSE.md`.