tree = {
    "TopFolder": {
        "Folder2": None,
        "image1.png": None,
        "image2.png": None,
        "image3.png": None,
        "shared" :{
        "Folder3": {
        "File1.txt": None,
        "file2.txt": None,
        "file3.txt": None
        },
        "File4.txt": None
        },
    },
}

# ANSI color codes
COLORS = {
    "folder": "\033[1;34m",  # Bold Blue
    "file": "\033[0;37m",    # Gray
    "py": "\033[0;32m",      # Green
    "doc": "\033[0;36m",     # Cyan
    "reset": "\033[0m"
}

def colorize(name):
    """Add color based on file type"""
    if name.endswith(".py"):
        return COLORS["py"] + "📄 " + name + COLORS["reset"]
    elif name.endswith(".md") or name.endswith(".txt"):
        return COLORS["doc"] + "📄 " + name + COLORS["reset"]
    elif "." in name:
        return COLORS["file"] + "📄 " + name + COLORS["reset"]
    else:
        return COLORS["folder"] + "📂 " + name + COLORS["reset"]

def build_tree_lines(tree, prefix="", for_markdown=False):
    """Builds lines for both terminal and markdown"""
    lines = []
    entries = list(tree.keys())
    total = len(entries)

    for i, name in enumerate(entries):
        is_last = (i == total - 1)
        connector = "└── " if is_last else "├── "

        subtree = tree[name]
        icon_name = f"📂 {name}" if isinstance(subtree, dict) else f"📄 {name}"
        display_name = icon_name if for_markdown else colorize(name)

        lines.append(prefix + connector + display_name)

        if isinstance(subtree, dict):
            extension = "    " if is_last else "│   "
            lines.extend(build_tree_lines(subtree, prefix + extension, for_markdown))
    return lines

# Build both outputs
terminal_lines = build_tree_lines(tree, for_markdown=False)
markdown_lines = build_tree_lines(tree, for_markdown=True)

# Print to terminal with color
print("\n".join(terminal_lines))

# Write Markdown version to file
with open("tree_output.md", "w", encoding="utf-8") as f:
    f.write("```text\n")
    f.write("\n".join(markdown_lines))
    f.write("\n```")
