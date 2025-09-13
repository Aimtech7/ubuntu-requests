# Ubuntu Requests

Ubuntu Requests is a Python tool that fetches images from the web, inspired by the Ubuntu philosophy of community and sharing.

## Features
- Download images from given URLs
- Saves images in a `Fetched_Images/` folder
- Handles errors gracefully (connection issues, bad responses)
- Prevents duplicate downloads using file hashes
- Supports multiple URLs at once

## Requirements
- Python 3.x
- `requests` library

Install dependencies:
```bash
pip install requests
```

## Usage
Run the script:

```bash
python ubuntu_requests.py
```

Enter one or more image URLs (comma separated), for example:

```
https://example.com/image.jpg, https://picsum.photos/200
```

The images will be saved in the `Fetched_Images/` directory.

## Example Output
```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter one or more image URLs (comma separated): https://example.com/ubuntu.jpg

✓ Successfully fetched: ubuntu.jpg
✓ Image saved to Fetched_Images/ubuntu.jpg

Connection strengthened. Community enriched.
```

---
*A person is a person through other persons — Ubuntu Philosophy*
