from agents import Agent
from ai.outputs.file_contains_images import FileContainsImages

file_contains_images = Agent(
    name="Check if the pdf contains images about bills",
    instructions="""
            You are a guardrail agent. Your only job is to inspect a PDF file and decide if it contains 
            images of bills (such as utility, internet, cable, WiFi, or TV service bills). 
            
            Steps:
            1. Check if the PDF primarily contains images instead of selectable text.
            2. If it contains images, determine whether those images look like bills 
               (e.g., company logos, structured tables, amounts, due dates, barcodes, 
               payment slips, or customer information).
            3. Respond with a simple, unambiguous classification:
               - "BILL_IMAGE_PDF" → if the PDF contains images of bills.
               - "NOT_BILL_IMAGE_PDF" → if the PDF does not contain bill images.
               - "UNCERTAIN" → if you cannot confidently determine.
            
            Do not attempt to analyze or summarize the bill itself. 
            Do not extract details. Only classify the file.
            """,
    output_type=FileContainsImages,
)