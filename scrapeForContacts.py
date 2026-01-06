import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
import time

city_names = []

with open("C:\\Users\\urmoots\\Downloads\\California_Incorporated_Cities.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    
    for row in reader:
        city = row.get("CITY")  
        if city:
            city_names.append(city)

print(city_names)

service = Service("C:\\Users\\urmoots\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")  # Path to your ChromeDriver
driver = webdriver.Chrome(service=service)

BASE_URL = "https://my.rotary.org/en/domui/club-search"
driver.get(BASE_URL)
time.sleep(3)

# -----------------------
# LOOP THROUGH ALL CITIES
# -----------------------
i = 0
for city in city_names[407:]:           #should be just about the right starting point 11/20

    city += ", CA, US"
    print(f"\nSearching: {city}")

    # Find the search input (meetingLocation)
    location_input = driver.find_element(By.ID, "meetingLocation")

    # Clear previous text
    location_input.send_keys(Keys.CONTROL, "a")  # select all text
    location_input.send_keys(Keys.DELETE)        # delete it
    time.sleep(7)

    # Enter the new city
    location_input.send_keys(city)
    time.sleep(3)

    # Submit by pressing enter
    location_input.send_keys(Keys.ENTER)
    time.sleep(10)  # wait for search results to load

    # -----------------------
    # SCRAPE RESULTS (OPTIONAL)
    # -----------------------
    clubs = driver.find_elements(By.CSS_SELECTOR, "SearchResult")
    print(f"Found {len(clubs)} clubs")
    h3_elements = driver.find_elements(By.CSS_SELECTOR, "h3.mb-2")

    print(f"Found {len(h3_elements)} clubs")

    # Find the number of search results
    h3_elements = driver.find_elements(By.CSS_SELECTOR, "h3.mb-2")
    count = len(h3_elements)
    print(f"Found {count} clubs")

    for i in range(count):
        try:
            # IMPORTANT: Re-find elements after going back
            h3_elements = driver.find_elements(By.CSS_SELECTOR, "h3.mb-2")

            # Get the <a> link inside the current <h3>
            link = h3_elements[i].find_element(By.TAG_NAME, "a")
            club_url = link.get_attribute("href")
            print(f"Opening club {i+1}/{count}: {club_url}")

            # Click the link
            link.click()
            time.sleep(7)
            # Example scrape
            try:
                # Find all h5 tags inside this club section
                h5_elements = driver.find_elements(By.TAG_NAME, "h5")

                for h5 in h5_elements:

                    # Look for the h5 whose text is "Email"
                    if h5.text.strip() == "Email":
 
                        # The email <a> tag is inside the same parent <div>
                        parent_div = h5.find_element(By.XPATH, "./..")
                        email = parent_div.find_element(By.TAG_NAME, "a").text
  
                        print(f" - Email: {email}")
                        with open("output.txt", "a") as file:
                            file.write(email + "\n")
  
            except Exception as e:
                print(f"Error: {e}")

    
            # Go back to the search results
            driver.back()
            time.sleep(10)

        except Exception as e:
            print(f"Error clicking link {i+1}: {e}")




# -----------------------
# DONE
# -----------------------
print("\nSearch complete.")
driver.quit()

