

# QR Code Scanner WebApp

This is a simple, user-friendly web application that allows you to scan QR codes by uploading an image file. The app uses the free [QR Server API](https://goqr.me/api/doc/read-qr-code/) to decode QR codes without any server-side code on your end.

## Features

* Upload QR code images directly from your device.
* Instantly decode and display the QR code content.
* Copy the decoded text with one click.
* User-friendly interface with intuitive buttons.
* Pure client-side app with no backend dependencies.

## How It Works

1. User uploads a QR code image.
2. The image is sent to the QR Server API for decoding.
3. The decoded data is displayed in a text area.
4. User can copy the decoded text or close the result panel.

## Usage

* Click anywhere on the upload box to select a QR code image.
* Wait for the scanning process to complete.
* View the decoded text in the text box.
* Use the **Copy Text** button to copy the result to your clipboard.
* Click **Close** to reset the app for a new scan.

## Technologies Used

* HTML5 & CSS3 for layout and styling.
* JavaScript (Vanilla) for handling file input, API requests, and UI updates.
* [Font Awesome](https://fontawesome.com/) for icons.
* Google Fonts (Poppins) for typography.
* [QR Server API](https://goqr.me/api/doc/read-qr-code/) for QR code decoding.

## Installation

Simply clone or download the repo and open the `index.html` file in your browser:

```bash
git clone https://github.com/yourusername/QR-Code-Scanner-WebApp.git
cd QR-Code-Scanner-WebApp
open index.html
```

No additional dependencies or server setup required.

## Future Improvements

* Support live camera scanning.
* Add support for other barcode formats.
* Offline QR code decoding using JavaScript libraries.
* Enhanced UI/UX with animations and better mobile support.
