import json
import random
import string
import sys
import argparse

def load_config(config_file):
    """Load configuration from JSON file"""
    try:
        with open(config_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Configuration file '{config_file}' not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in configuration file '{config_file}'.")
        sys.exit(1)

def generate_password(config):
    """Generate a password based on configuration"""
    length = config.get('password_length', 8)
    required_chars_input = config.get('required_characters', [])
    
    # Handle required_characters as either an array or a string
    if isinstance(required_chars_input, str):
        # If it's a string, treat each character as an individual required character
        required_chars = list(required_chars_input)
    else:
        # If it's an array, use it as is
        required_chars = required_chars_input
    
    include_numbers = config.get('include_numbers', False)
    include_mixed_case = config.get('include_mixed_case', False)
    
    # Build character pool
    char_pool = list(string.ascii_lowercase)  # Always include lowercase
    
    if include_mixed_case:
        char_pool.extend(string.ascii_uppercase)
    
    if include_numbers:
        char_pool.extend(string.digits)
    
    # Add required characters to the pool
    char_pool.extend(required_chars)
    
    # Ensure password is long enough for all requirements
    min_length = 1 if required_chars else 0  # Only need space for one required character
    if include_numbers:
        min_length += 1
    if include_mixed_case:
        min_length += 2  # At least one uppercase and one lowercase
    
    if length < min_length:
        print(f"Warning: Password length {length} is too short for requirements. Using {min_length} instead.")
        length = min_length
    
    # Generate password
    password = []
    
    # Add one random required character if any are specified
    if required_chars:
        password.append(random.choice(required_chars))
    
    # Add at least one number if required
    if include_numbers:
        password.append(random.choice(string.digits))
    
    # Add at least one uppercase and one lowercase if mixed case is required
    if include_mixed_case:
        password.append(random.choice(string.ascii_uppercase))
        password.append(random.choice(string.ascii_lowercase))
    
    # Fill the rest with random characters from the pool
    remaining_length = length - len(password)
    password.extend(random.choices(char_pool, k=remaining_length))
    
    # Shuffle the password to avoid predictable patterns
    random.shuffle(password)
    
    return ''.join(password)

def main():
    parser = argparse.ArgumentParser(description='Generate a random password based on configuration.')
    parser.add_argument('--config', default='password_options.json',
                        help='Path to configuration file (default: password_options.json)')
    parser.add_argument('--length', type=int, 
                        help='Override password length from config')
    parser.add_argument('--output', '-o', 
                        help='Output file to save the password')
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Override length if specified
    if args.length:
        config['password_length'] = args.length
    
    # Generate password
    password = generate_password(config)
    
    # Output the password
    if args.output:
        with open(args.output, 'w') as f:
            f.write(password)
        print(f"Password saved to {args.output}")
    else:
        print(f"Generated password: {password}")

if __name__ == "__main__":
    main()