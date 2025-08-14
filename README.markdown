# Huffman Coding File Compressor

A professional file compression and decompression tool built using Huffman Coding with a Streamlit-based user interface. This tool provides efficient, lossless compression for text files and a user-friendly interface for both technical and non-technical users.

## Features

- **Lossless Compression**: Utilizes Huffman Coding for optimal prefix-free encoding.
- **User-Friendly Interface**: Streamlit UI with file upload/download and real-time compression metrics.
- **Compression Metrics**: Displays original and compressed file sizes with compression ratio.
- **Support for Text Files**: Handles text file compression and decompression.
- **Error Handling**: Robust handling of empty files and invalid inputs.

## Prerequisites

- Python 3.8 or higher
- Required Python packages (listed in `requirements.txt`)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd huffman-coding-compressor
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit application:
   ```bash
   streamlit run huffman_coding.py
   ```

2. Access the application in your browser (typically at `http://localhost:8501`).

3. **Compression**:
   - Select "Compress" from the operation menu.
   - Upload a text file.
   - Click "Compress File" to generate a compressed `.bin` file and a `.pkl` codes file.
   - Download both files for later decompression.

4. **Decompression**:
   - Select "Decompress" from the operation menu.
   - Upload the compressed `.bin` file and the corresponding `.pkl` codes file.
   - Click "Decompress File" to generate the original text file.
   - Download the decompressed file.

## Project Structure

- `huffman_coding.py`: Main application with Huffman Coding logic and Streamlit UI.
- `requirements.txt`: Lists required Python packages.
- `README.md`: Project documentation (this file).

## How It Works

The tool implements Huffman Coding, a lossless compression algorithm that:
1. Builds a frequency table of characters in the input text.
2. Constructs a Huffman Tree using a priority queue for optimal encoding.
3. Generates prefix-free codes for each character.
4. Compresses the input into a binary format and saves the code dictionary.
5. Decompresses using the saved codes to reconstruct the original file.

## Limitations

- Currently supports text files only.
- Large files may require significant memory due to in-memory compression.
- Both compressed file and codes file are required for decompression.

## Contributing

Contributions are welcome! Please:
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/YourFeature`).
3. Commit your changes (`git commit -m 'Add YourFeature'`).
4. Push to the branch (`git push origin feature/YourFeature`).
5. Open a pull request.

## License

This project is licensed under the MIT License.

## Contact

For issues or inquiries, please open an issue on the repository or contact the maintainer.