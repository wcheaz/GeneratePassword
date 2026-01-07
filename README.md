# Password Generator

A simple Python script that generates random passwords based on configuration from a JSON file.

## Setup

1. Copy the template configuration file:
   ```bash
   cp password_options.template.json password_options.json
   ```

2. Edit `password_options.json` to customize your password requirements.

## Usage

Generate a password with default settings:
```bash
python password_generator.py
```

Use a different configuration file:
```bash
python password_generator.py --config my_config.json
```

Override password length:
```bash
python password_generator.py --length 16
```

Save password to a file:
```bash
python password_generator.py --output my_password.txt
```

## Configuration Options

The configuration file supports the following options:

- `password_length`: Length of the generated password (integer)
- `required_characters`: List of special characters to include (array or string)
- `include_numbers`: Whether to include numbers (boolean)
- `include_mixed_case`: Whether to include both uppercase and lowercase letters (boolean)

### Example Configuration

```json
{
  "password_length": 12,
  "required_characters": ["@", "#", "$"],
  "include_numbers": true,
  "include_mixed_case": true
}
```

### Required Characters Format

The `required_characters` field accepts two formats:

1. Array format: `["@*()"]`
2. String format: `"@*()"` (each character is treated individually)

Only one character from the required characters list will be included in the generated password.