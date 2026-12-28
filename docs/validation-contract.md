# Validate the sample document

A pull request targeting `main` must add only `docs/ac006-webhook-test.md`. The approved sample is a regular, non-executable file containing 128 bytes of UTF-8 text. Its first line starts with `# ` followed by a nonempty title. The check also compares the SHA-256 digest with the approved sample.

The base branch holds the [validation script](../.github/check_markdown.py) and [draft policy](testing/validation-policy.json). Keep the sample out of the base branch. The check compares the full base and proposed trees, so update a stale proposal before validating.

## Check locally

Use a clean checkout of the trusted base with the proposed commit already available in the same Git object database. Set `PR_HEAD` to its full 40-character commit ID. From the repository root, run

```sh
python3 -I .github/check_markdown.py
```

Exit code zero means the document matches. The script never checks out the proposed branch. A passing result does not authorize publishing or merging.
