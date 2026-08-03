def generate_dataset():
    print("=" * 50)
    print("Dataset Generator")
    print("=" * 50)

    prompt = input("Enter a prompt: ")

    sample = {
        "instruction": prompt,
        "response": "This is a sample AI-generated response."
    }

    print("\nGenerated Training Example:")
    print(sample)

def generate_dataset():
    print("=" * 50)
    print("Dataset Generator")
    print("=" * 50)

    prompt = input("Enter a prompt: ")

    sample = {
        "instruction": prompt,
        "response": "This is a sample AI-generated response."
    }

    print("\nGenerated Training Example:\n")
    print(sample)


if __name__ == "__main__":
    generate_dataset()