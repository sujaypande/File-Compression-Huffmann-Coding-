# Huffman Coding File Compressor

A professional file compression and decompression tool built using **Huffman Coding** with a **Streamlit**-based user interface.  
This tool provides efficient, lossless compression for text files and a user-friendly interface for both technical and non-technical users.

---

## 🚀 Features

- **Lossless Compression**: Utilizes Huffman Coding for optimal prefix-free encoding.
- **User-Friendly Interface**: Streamlit UI with file upload/download and real-time compression metrics.
- **Compression Metrics**: Displays original and compressed file sizes with compression ratio.
- **Support for Text Files**: Handles text file compression and decompression.
- **Error Handling**: Robust handling of empty files and invalid inputs.

---

## 📋 Prerequisites

- Python **3.8 or higher**
- Required Python packages (listed in `requirements.txt`)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd huffman-coding-compressor

Create a virtual environment (optional but recommended):

bash
Copy
Edit
python -m venv venv
# Mac/Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
▶ Usage
Run the Streamlit application:

bash
Copy
Edit
streamlit run huffman_coding.py
Then open your browser at http://localhost:8501.

📦 Compression
Select "Compress" from the operation menu.

Upload a text file.

Click "Compress File" to generate:

.bin compressed file

.pkl codes file

Download both files for later decompression.

🔓 Decompression
Select "Decompress" from the operation menu.

Upload the .bin file and the .pkl codes file.

Click "Decompress File" to restore the original file.

Download the decompressed file.

📂 Project Structure
bash
Copy
Edit
huffman_coding.py       # Main application with Huffman Coding logic and Streamlit UI
requirements.txt        # Required Python packages
README.md               # Project documentation
🧠 How It Works
Builds a frequency table of characters in the input text.

Constructs a Huffman Tree using a priority queue.

Generates prefix-free codes for each character.

Compresses the input into binary format and stores the code dictionary.

Decompresses using the saved codes to reconstruct the original file.

⚠ Limitations
Supports text files only.

Large files may require significant memory due to in-memory compression.

Both the compressed file and the codes file are required for decompression.

