from pypdf import PdfReader
def load_pdf(path):

  reader= PdfReader(path)
  text= ""
  for page in reader.pages:
     text+= page.extract_text()
  return text

if __name__== "_main_":
   text= load_pdf("sample.pdf/Abdul Kabir Khan - Professional Resume.pdf")
   print(text[0:300])
