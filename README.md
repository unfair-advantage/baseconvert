# img-to-base64

A single Python script with no dependencies that converts images into base64 data URIs, ready to embed directly into HTML or CSS.

Useful when you want to ship a small self-contained HTML file without separate image assets, inline icons or backgrounds into a stylesheet, or work in environments where external file references are inconvenient (email templates, embedded webviews, single-file tools).

## Usage

Place your images in an `assets/` folder next to the script, then run:

```
python3 convert_to_base64.py
```

Each image gets a corresponding `.txt` file in `bases/`. The file contains a single line:

```
data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...
```

Paste that line as the `src` of an `<img>` tag or the `url()` value in CSS and you're done.

## Supported formats

png, jpg, gif, webp, bmp, svg, ico

## Requirements

Python 3. No third-party packages.
