# Etsy SEO Images Platform

A powerful, automated image optimization and EXIF keyword injector platform designed specifically for Etsy image SEO.

## Background
Originally built as command-line scripts (`code.py` and `injector.py`), this tool has been completely transformed into a modern, user-friendly web interface. It allows users to quickly batch rename their product images to specific base keywords and physically inject deep keyword tags into the invisible EXIF metadata (JPEG) and PNG chunks (PNG) to maximize discoverability across search engines.

## Features
- **Modern User Interface**: A sleek, dark-mode, glassmorphism web interface.
- **Batch Image Renaming**: Sequentially renames dozens of images relative to your desired target keyword (e.g., `buy-leather-bags.jpg`, `buy-leather-bags-2.jpg`).
- **EXIF Metadata Injection**: Embeds keyword phrases into `UserComment`, `ImageDescription`, and `XPKeywords` properties so search algorithm crawlers have more context.
- **One-Click Local Launcher**: No terminal experience needed. Automatically handles Python virtual environments and dependencies.
- **ZIP Download**: Instantly packages all processed images into a downloadable ZIP archive.

## How to Use

### On Windows
1. Ensure **Python** is installed on your machine and available in your `PATH`.
2. Double-click the `start.bat` file.
   - The launcher will automatically create a virtual environment, install necessary libraries from `requirements.txt`, start a local Flask server, and open your default web browser to the application page.

### On Mac/Linux
1. Ensure **Python 3** is installed on your system.
2. Open your Terminal, navigate to the project folder, and run:
   ```bash
   chmod +x start.sh
   ./start.sh
   ```

### Application Interface (All Platforms)
3. In the web interface:
   - **Upload Images**: Drag and drop your product images (`.jpg`, `.jpeg`, `.png`).
   - **Main Keyword**: Enter the main anchor keyword you want the filenames rename to.
   - **Inject Metadata**: Either upload a `.txt` file containing your SEO keywords (one per line) or type them manually.
   - **Optimize**: Click the build button and let it run!
4. Download the resulting `.zip` archive containing your fully optimized files.
