import os
import requests
from bs4 import BeautifulSoup
from google.colab import files
import shutil

# url 
company_url = "https://www.ril.com/investors/subsidiaries-associates/retail-investor-relations"  # investor relatioin pg
download_folder = "/content/annual_reports"

os.makedirs(download_folder, exist_ok=True)
response = requests.get(company_url) #ferch webpage
soup = BeautifulSoup(response.text, "html.parser")

pdf_links = []#search all pdf links
for link in soup.find_all("a", href=True):
    href = link["href"]
    if ".pdf" in href.lower() and "annual" in href.lower():  # filter PDFs with word containing , "annual"
        if href.startswith("http"):
            pdf_links.append(href)
        else:
            pdf_links.append(company_url.rstrip("/") + "/" + href.lstrip("/"))

print(f"found {len(pdf_links)} reports")

#downloading pdf
for url in pdf_links:
    filename = os.path.join(download_folder, url.split("/")[-1])
    print(f"downloading {url} -> {filename}")
    try:
        r = requests.get(url, stream=True)
        with open(filename, "wb") as f:
            for chunk in r.iter_content(1024):
                f.write(chunk)
    except Exception as e:
        print(f"Failed to download {url}: {e}")

print("all reports downloaded")

shutil.make_archive("/content/annual_reports", 'zip', download_folder)#zip folder
print("reports zipped")

files.download("/content/annual_reports.zip") #download to local machine