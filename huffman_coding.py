import heapq
import os
from collections import Counter
import streamlit as st
import pickle

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

class HuffmanCoding:
    def __init__(self):
        self.codes = {}
        self.reverse_codes = {}

    def build_frequency_table(self, data):
        return Counter(data)

    def build_huffman_tree(self, freq_table):
        heap = []
        for char, freq in freq_table.items():
            heapq.heappush(heap, HuffmanNode(char, freq))
        
        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            internal = HuffmanNode(None, left.freq + right.freq)
            internal.left = left
            internal.right = right
            heapq.heappush(heap, internal)
        return heap[0]

    def build_codes(self, node, current_code=""):
        if node is None:
            return
        if node.char is not None:
            self.codes[node.char] = current_code or "0"
            self.reverse_codes[current_code] = node.char
        self.build_codes(node.left, current_code + "0")
        self.build_codes(node.right, current_code + "1")

    def compress(self, data):
        if not data:
            return None, None
        
        freq_table = self.build_frequency_table(data)
        if len(freq_table) == 1:
            char, freq = next(iter(freq_table.items()))
            self.codes[char] = "0"
            self.reverse_codes["0"] = char
        else:
            root = self.build_huffman_tree(freq_table)
            self.build_codes(root)
        
        encoded = "".join(self.codes[char] for char in data)
        padding = 8 - (len(encoded) % 8)
        encoded += "0" * padding
        padded_info = "{0:08b}".format(padding)
        
        compressed_data = padded_info + encoded
        byte_array = bytearray()
        for i in range(0, len(compressed_data), 8):
            byte = compressed_data[i:i+8]
            byte_array.append(int(byte, 2))
        
        return byte_array, self.codes

    def decompress(self, compressed_data, codes):
        if not compressed_data:
            return None
        
        self.reverse_codes = {code: char for char, code in codes.items()}
        padding = int(compressed_data[:8], 2)
        encoded_data = compressed_data[8:-padding] if padding else compressed_data[8:]
        
        current_code = ""
        decoded = []
        for bit in encoded_data:
            current_code += bit
            if current_code in self.reverse_codes:
                decoded.append(self.reverse_codes[current_code])
                current_code = ""
        
        return "".join(decoded)

def main():
    st.set_page_config(page_title="Huffman Coding Compressor", layout="wide")
    st.title("📦 Huffman Coding File Compressor")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("File Operations")
        operation = st.radio("Choose operation:", ("Compress", "Decompress"))
        uploaded_file = st.file_uploader("Choose a file", type=["txt", "bin"])
        
        if uploaded_file:
            if operation == "Compress":
                if st.button("Compress File"):
                    with st.spinner("Compressing..."):
                        huffman = HuffmanCoding()
                        data = uploaded_file.read().decode('utf-8', errors='ignore')
                        compressed_data, codes = huffman.compress(data)
                        
                        if compressed_data:
                            original_size = len(data.encode('utf-8'))
                            compressed_size = len(compressed_data)
                            compression_ratio = (1 - compressed_size / original_size) * 100
                            
                            st.success(f"Compression complete! Ratio: {compression_ratio:.2f}%")
                            st.download_button(
                                label="Download Compressed File",
                                data=bytes(compressed_data),
                                file_name="compressed.bin",
                                mime="application/octet-stream"
                            )
                            
                            # Save codes for decompression
                            codes_file = pickle.dumps(codes)
                            st.download_button(
                                label="Download Codes File",
                                data=codes_file,
                                file_name="codes.pkl",
                                mime="application/octet-stream"
                            )
                            
                            st.metric("Original Size", f"{original_size} bytes")
                            st.metric("Compressed Size", f"{compressed_size} bytes")
                        
            elif operation == "Decompress":
                codes_file = st.file_uploader("Upload codes file (.pkl)", type=["pkl"])
                if codes_file and st.button("Decompress File"):
                    with st.spinner("Decompressing..."):
                        huffman = HuffmanCoding()
                        compressed_data = uploaded_file.read()
                        binary_data = "".join(format(byte, '08b') for byte in compressed_data)
                        codes = pickle.load(codes_file)
                        
                        decompressed_data = huffman.decompress(binary_data, codes)
                        if decompressed_data:
                            st.success("Decompression complete!")
                            st.download_button(
                                label="Download Decompressed File",
                                data=decompressed_data,
                                file_name="decompressed.txt",
                                mime="text/plain"
                            )

    with col2:
        st.header("Information")
        st.info("""
        This tool uses Huffman Coding for efficient file compression and decompression.
        Features:
        - Lossless compression
        - Optimal prefix codes
        - Text file support
        - Visual compression metrics
        
        How to use:
        1. For compression: Upload a text file and download both compressed file and codes file
        2. For decompression: Upload both compressed file (.bin) and codes file (.pkl)
        """)

if __name__ == "__main__":
    main()