# Neon QR Generator

A professional, modern QR code generator with a sleek neon-themed user interface built with Python and Tkinter.

## Features

- 🎨 **Professional Neon UI** - Beautiful dark theme with cyan neon accents
- ⚡ **Real-time Preview** - See your QR code instantly after generation
- 🗑️ **Auto-cleanup** - Automatically deletes QR codes older than 7 days
- 💾 **Local Storage** - All QR codes saved in `qr_history` folder
- 🎯 **Simple & Fast** - Generate QR codes with just a few clicks

## Requirements

- Python 3.6+
- Required packages:
  - `qrcode`
  - `Pillow` (PIL)
  - `tkinter` (usually included with Python)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/QR_Gen.git
cd QR_Gen
```

2. Install required packages:
```bash
pip install qrcode Pillow
```

## Usage

Run the application:
```bash
python gen.py
```

1. Enter your text or URL in the input field
2. Click "Generate QR Code"
3. Your QR code will be displayed and saved automatically

## Project Structure

```
QR_Gen/
├── gen.py              # Main application file
├── qr_history/         # Generated QR codes (auto-created)
└── README.md           # This file
```

## Features in Detail

- **Professional Neon Design**: Clean, modern interface with smooth animations
- **Auto-cleanup**: Old QR codes are automatically removed after 7 days
- **Timestamped Files**: Each QR code is saved with a unique timestamp
- **Focus States**: Interactive input field with neon glow effects

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
