<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# unicode_linebreak

**Where a line may end**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

[العربية](../../README.md) · **English**

</div>

Lines do not break at spaces alone: punctuation stays with its word, numbers stay whole, and Chinese breaks between its characters. This package finds every place where a line may or must end. The data is Unicode 18.0.

## Features

- For every character: a break after it is prohibited, allowed or mandatory
- Line endings of every kind
- Passes every case of the official Unicode test file

## Installation

With [Supax](https://github.com/sultan-language/supax), in the project's directory:

```sh
supax add unicode_linebreak
```

## Modules

| Module | Arabic name | Contents |
|---|---|---|
| `unicode_linebreak` | `فصل_أسطر_يونيكود` | The line breaks |

## Notes

- Thai and similar scripts need a dictionary to break between words, which this package does not have.

## License

The code is under [MIT](../../LICENSE); the tables and the test files from Unicode are under [Unicode-3.0](../../LICENSE-UNICODE).
