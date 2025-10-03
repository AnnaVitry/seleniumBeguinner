from selenium import webdriver
from selenium.webdriver.common.by import By
import csv

driver = webdriver.Chrome()
driver.get("https://distilleriechatel.com/collections/all")
web_title = driver.title
driver.implicitly_wait(3)

div = driver.find_elements(By.CLASS_NAME, "grid__item")

data = []

for elements in div:
    title = elements.find_element(By.CLASS_NAME, 'title').text
    price = elements.find_element(By.CLASS_NAME, 'price').text
    category = elements.find_element(By.CLASS_NAME, 'category').text
    print(category)

    data.append({
        'title': title,
        'category': category,
        'price': price
    })

    with open('chatel.csv', 'w', newline='') as csvfile:
        fieldnames = ['title', 'category', 'year', 'price']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


driver.close()
