import wikipedia
import requests
import os

# 1. Ask the user what to search for
inp = input("\nEnter Keyword to search: ")
results = wikipedia.search(inp)

# 2. Display article results
print("\n-----Available Articles-----")
for count, x in enumerate(results, start=1):
    print("=>", count, x)

# 3. Let the user choose an article
opt = int(input("\nEnter the article number: "))
page_title = results[opt - 1]
print(f"\nFetching data for '{page_title}'...")

# Fetch the page data
page = wikipedia.page(page_title)
imgs = page.images

# 4. Check for images and display them as a menu
if not imgs:
    print("\nNo images found on this page.")
else:
    print(f"\n-----Found {len(imgs)} images-----")
    for count, img_url in enumerate(imgs, start=1):
        # We split the URL to just show the filename so the list is easier to read
        file_name = img_url.split("/")[-1] 
        print(f"=> {count}: {file_name}")
    
    # 5. Let the user choose which image to download
    img_opt = int(input("\nEnter the image number to download: "))
    selected_img_url = imgs[img_opt - 1]
    
    # Extract the filename to use when saving it to your computer
    save_name = selected_img_url.split("/")[-1]
    
    print(f"\nDownloading: {save_name}...")
    
    # 6. Download and save the image
    response = requests.get(selected_img_url)
    
    # Check if the download was successful (Status code 200 means "OK")
    if response.status_code == 200:
        # Open a new file in "write-binary" (wb) mode and save the image data
        with open(save_name, 'wb') as file:
            file.write(response.content)
        print(f"Success! Image saved to your current folder as: {save_name}")
    else:
        print("Error: Failed to download the image.")