from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pytest

@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

def test_add_word(browser):
    browser.get('http://localhost:8000')
    
    # Find input field and add a word
    word_input = browser.find_element(By.ID, 'wordInput')
    word_input.send_keys('hello')
    word_input.send_keys(Keys.RETURN)
    
    # Check if word appears in poem display
    poem_display = browser.find_element(By.ID, 'poemDisplay')
    assert 'hello' in poem_display.text
    
    # Verify contributors count increased
    contributors = browser.find_element(By.ID, 'contributors')
    assert contributors.text == '1'

def test_word_validation(browser):
    browser.get('http://localhost:8000')
    
    # Try adding invalid input (numbers)
    word_input = browser.find_element(By.ID, 'wordInput')
    word_input.send_keys('123')
    word_input.send_keys(Keys.RETURN)
    
    # Check that word wasn't added
    word_count = browser.find_element(By.ID, 'wordCount')
    assert word_count.text == '0'

def test_persistence(browser):
    browser.get('http://localhost:8000')
    
    # Add a word
    word_input = browser.find_element(By.ID, 'wordInput')
    word_input.send_keys('test')
    word_input.send_keys(Keys.RETURN)
    
    # Refresh page
    browser.refresh()
    
    # Verify word still exists
    poem_display = browser.find_element(By.ID, 'poemDisplay')
    assert 'test' in poem_display.text