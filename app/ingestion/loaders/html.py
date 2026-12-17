from bs4 import BeautifulSoup
import logfire

def parse_html(file_path:str):
    #Parse HTML content using Beautifulsoup to extract readable text for RAG
    with logfire.span("HTML Parsing",filename=file_path):
        try:
            with open(file_path,'r',encoding='utf-8',errors='ignore') as f:
                content=f.read()
            soup=BeautifulSoup(content,'html.parser')

            # remove junk (scripts,Styles,Metadata)
            for script in soup(["script","style","meta","noscript"]):
                script.decompose()

            #Extract text
            text=soup.get_text(separator="\n")

            """
            #Clean Whitespace (Collapse multiple new lines)
            lines=(line.strip() for line in text.splitlines())
            chunks=(phrase.strip() for line in lines for phrase in line.split(" "))
            text_clean='\n'.join(chunk for chunk in chunks if chunk)
            """
            
            lines = (line.strip() for line in text.splitlines())
            chunks = (" ".join(line.split()) for line in lines)
            text_clean = '\n'.join(chunk for chunk in chunks if chunk)



            return text_clean
        except Exception as e:
            logfire.error(f"HTML Parse Failed: {e}")
            raise e