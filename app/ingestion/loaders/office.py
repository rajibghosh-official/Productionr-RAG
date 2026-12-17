import logfire
from unstructured.partition.auto import partition

def Parse_office(file_path:str):
    #Parse office documents (.docx or .pptx) using the unstructured
    with logfire.span("Office Document Parsing"):
        try:
            #unstructured automatically detect it is docx or pptx
            elements=partition(filename=file_path)
            full_text="\n".join([str(el) for el in elements])

            if not full_text.strip():
                logfire.warning(f"Unstructured returned empty text for {file_path}")
            else:
                logfire.info(f"Successfully parsed {len(full_text)} characters")

            return full_text
        except Exception as e:
            logfire.error(f"Office Parsed Failed: {e}")
            raise e