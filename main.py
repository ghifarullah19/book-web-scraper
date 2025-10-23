from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager

def scraper(url):

  output_data = {
    'metadata': {
      'source_url': url,
      'total_books_scraped_from_homepage': 0,
    },
    'all_book_categories': [],
    'historical_fiction_books': []
  }
  
  options = Options()
  options.add_argument('-headless')
  driver_path = r'msedgedriver.exe' 
  service = EdgeService(executable_path=driver_path)
  
  driver = None

  try:

    driver = webdriver.Edge(service=service, options=options)
    driver.get(url)

    try:
      wait = WebDriverWait(driver, timeout=10)
      wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'side_categories')))
    except:
      raise LookupError('There is no element specified')
    
    content = driver.page_source
    soup = BeautifulSoup(content, 'html.parser')

    total_books = soup.select_one('form.form-horizontal strong')
    if total_books:
      output_data['metadata']['total_books_scraped_from_homepage'] = int(total_books.text)

    categories_name = []
    for category in soup.find_all('ul')[1].find_all('ul')[0].find_all('li'):
      category_name = category.find('a').text
      category_name = category_name.replace(' ', '')
      category_name = category_name.replace('\n', '')

      categories_name.append(category_name)
    
    output_data['all_book_categories'] = categories_name

    # driver.quit()

    current_page = url + '/catalogue/category/books/historical-fiction_4/index.html'
    base_page = url + '/catalogue/category/books/historical-fiction_4/'

    while current_page:
      driver.get(current_page)

      try:
        wait = WebDriverWait(driver, timeout=10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, 'section')))
      except:
        raise LookupError('There is no element specified')
      
      content = driver.page_source
      soup = BeautifulSoup(content, 'html.parser')
    
      for course in soup.find_all('li', class_='col-xs-6 col-sm-4 col-md-3 col-lg-3'):
        title = course.select('h3 > a')[0].get('title')
        price = float(course.find('p', class_='price_color').text[1:])
        rating = 0

        if course.find('p', class_="star-rating One"):
          rating = 1
        elif course.find('p', class_="star-rating Two"):
          rating = 2
        elif course.find('p', class_="star-rating Three"):
          rating = 3
        elif course.find('p', class_="star-rating Four"):
          rating = 4
        elif course.find('p', class_="star-rating Five"):
          rating = 5
        else:
          rating = 0
        
        output_data['historical_fiction_books'].append({
          'title': title, 
          'price_gbp': price, 
          'rating_stars': rating
        })
      
      next_link = soup.find('li', class_='next')

      if next_link:
        next_href = next_link.find('a')['href']
        current_page = urljoin(base_page, next_href)
      else:
        current_page = None

    driver.quit()
    return output_data
  
  except Exception as e:
    print('An error occured: ', e)
    driver.quit()

if __name__ == '__main__':
  url = 'https://books.toscrape.com/'

  data = scraper(url)

  with open('book.json', 'w') as json_file:
    json.dump(data, json_file, indent=4)