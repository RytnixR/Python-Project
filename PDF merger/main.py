import os
from PyPDF2 import PdfMerger

def merge_pdfs(output_filename, *pdf_files):
    """
    Merges multiple PDF files into a single PDF document using PyPDF2.
    
    :param output_filename: The name/path of the final merged PDF.
    :param pdf_files: Variable number of PDF file paths to merge.
    """
    # Create an instance of the PdfMerger class from PyPDF2
    merger = PdfMerger()
    
    try:
        print("Starting PyPDF2 merger...")
        
        # Loop through all the provided PDF files
        for pdf in pdf_files:
            if os.path.exists(pdf):
                print(f"Appending: {pdf}")
                merger.append(pdf)
            else:
                print(f"Warning: File not found, skipping -> {pdf}")
        
        # Write the combined data into the final output file
        with open(output_filename, "wb") as output_file:
            merger.write(output_file)
            
        print(f"\nSuccess! All PDFs successfully merged into: {output_filename}")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        
    finally:
        # Always close the merger to free up computer memory
        merger.close()

# --- HOW TO RUN THE CODE ---
if __name__ == "__main__":
    # 1. Define where you want to save the final result
    final_output = "merged_document_pypdf2.pdf"
    
    # 2. List the PDFs you want to merge (in the exact order you want them combined)
    files_to_merge = [
        "1.pdf",
        "2.pdf",
        "3.pdf"
    ]
    
    # 3. Call the function
    merge_pdfs(final_output, *files_to_merge)