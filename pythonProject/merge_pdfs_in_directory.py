import os
from PyPDF2 import PdfMerger

def merge_pdfs_in_directory(directory, output_filename="merged_output.pdf"):
    # Ensure directory exists
    if not os.path.isdir(directory):
        print(f"Error: '{directory}' is not a valid directory.")
        return

    # Collect all PDF files
    pdf_files = [f for f in os.listdir(directory) if f.lower().endswith(".pdf")]
    pdf_files.sort()  # Sort alphabetically for consistent order

    if not pdf_files:
        print("No PDF files found in the specified directory.")
        return

    # Create merger object
    merger = PdfMerger()

    # Merge PDFs
    for pdf in pdf_files:
        pdf_path = os.path.join(directory, pdf)
        print(f"Adding: {pdf_path}")
        merger.append(pdf_path)

    # Output file path
    output_path = os.path.join(directory, output_filename)

    # Write merged PDF
    merger.write(output_path)
    merger.close()

    print(f"\n✅ Merged PDF created successfully: {output_path}")

if __name__ == "__main__":
    # Automatically use 'dir_mult_pdfs' in the project root
    target_directory = os.path.join(os.getcwd(), "dir_mult_pdfs")
    merge_pdfs_in_directory(target_directory)
