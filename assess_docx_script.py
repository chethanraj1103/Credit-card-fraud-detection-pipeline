import sys
import subprocess
import os

def install_and_import():
    try:
        import docx
    except ImportError:
        print("Installing python-docx...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
        import docx
    return docx

docx = install_and_import()

def assess_docx(file_path):
    print(f"Reading document: {file_path}")
    doc = docx.Document(file_path)
    
    with open("docx_assessment.txt", "w", encoding="utf-8") as f:
        f.write("=== DOCX ASSESSMENT REPORT ===\n\n")
        
        for i, p in enumerate(doc.paragraphs):
            if not p.text.strip(): 
                continue # skip empty lines to keep the report concise
            
            f.write(f"--- Paragraph {i+1} ---\n")
            f.write(f"Text: {p.text}\n")
            
            # Paragraph formatting
            pf = p.paragraph_format
            align = pf.alignment
            line_spacing = pf.line_spacing
            
            f.write(f"Paragraph Style: {p.style.name}\n")
            f.write(f"Alignment: {align}\n")
            f.write(f"Line Spacing: {line_spacing}\n")
            
            # Gather formatting from runs
            fonts = set()
            sizes = set()
            bolds = set()
            italics = set()
            
            for run in p.runs:
                if run.text.strip():
                    fonts.add(run.font.name or "Style Default")
                    if run.font.size:
                        sizes.add(str(run.font.size.pt) + " pt")
                    else:
                        sizes.add("Style Default Size")
                    if run.bold: bolds.add("Yes")
                    if run.italic: italics.add("Yes")
            
            f.write(f"Fonts used: {', '.join(fonts) if fonts else 'Style Default'}\n")
            f.write(f"Sizes used: {', '.join(sizes) if sizes else 'Style Default Size'}\n")
            f.write(f"Contains Bold: {'Yes' if bolds else 'No'}\n")
            f.write(f"Contains Italic: {'Yes' if italics else 'No'}\n\n")
            
    print("Finished writing assessment to docx_assessment.txt")

if __name__ == "__main__":
    file_path = "INTERNSHIP SPECIALIZED -CSE - CSE7302_INTERNSHIP REPORT TEMPLATE (1).docx"
    assess_docx(file_path)
