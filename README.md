# ASCII Folder Structure Generator

A simple Python script that generates a visual folder structure representation with both terminal output (colored) and markdown output.

## Features

- Generates tree-like folder structure visualization
- Color-coded terminal output with emojis
- Markdown output for documentation
- Customizable folder structure via Python dictionary

## Usage

Run the script to generate both terminal and markdown outputs:

```bash
python ascii_folder_struct.py
```

## Output

- **Terminal**: Colored, emoji-enhanced folder tree
- **Markdown**: Clean text representation saved to `tree_output.md`

## Screenshot
![screenshot](folder_struct.png)


## Customization

Edit the `tree` dictionary in the script to modify the folder structure. The script automatically handles:
- Folder vs file detection
- Proper tree connectors (├──, └──, │)
- Color coding based on file extensions
- Emoji icons for visual appeal

## Requirements

- Python 3.x
- No external dependencies required

## License

This project is open source and available under the MIT License.
