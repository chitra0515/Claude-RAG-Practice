# This demo uses simulated Claude responses to practice extracting answer text.


def get_answer(blocks):
    # Keep the text from every block whose type is "text".
    # If there are several text blocks, join them with a newline (\n).
    return "\n".join(
        block["text"] for block in blocks if block["type"] == "text"
    )


# Use the same answer in all three examples so we can test whether
# get_answer() finds it when its position in the list changes.
answer = {
    "type": "text",
    "text": (
        "The team patched the memory allocation error. Critical failures "
        "fell by 40% in simulated stress tests. The database timeout fix "
        "was planned for the next release."
    ),
}

examples = {
    # The answer is the only block.
    "Text only": [answer],

    # A thinking summary comes before the answer.
    "With a thinking summary": [
        {
            "type": "thinking",
            "thinking": "Compare the completed patch with the planned fix.",
            "signature": "simulated-signature",  # Placeholder for this demo.
        },
        answer,
    ],

    # A redacted thinking block contains opaque data.
    "With redacted thinking": [
        {"type": "redacted_thinking", "data": "simulated-opaque-data"},
        answer,
    ],
}

# .items() gives us each example's label and its list of blocks.
for label, blocks in examples.items():
    print(label)

    # Print the block types so you can see what each reply contains.
    print("Blocks received:", [block["type"] for block in blocks])

    # Display the answer text selected by get_answer().
    print(get_answer(blocks))

    # Add a blank line before the next example.
    print()
