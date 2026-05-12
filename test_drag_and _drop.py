# Import required libraries
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# -----------------------------
# Pytest Fixture
# -----------------------------
@pytest.fixture
def driver():
    """
    Launch Chrome browser and close after test execution
    """

    # Setup Chrome WebDriver
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    # Maximize browser window
    driver.maximize_window()

    # Implicit wait
    driver.implicitly_wait(10)

    yield driver

    # Close browser
    driver.quit()


# -----------------------------
# Reusable Function
# -----------------------------
def switch_to_demo_frame(driver):
    """
    Switch to iframe containing drag and drop elements
    """

    frame = driver.find_element(By.CLASS_NAME, "demo-frame")
    driver.switch_to.frame(frame)


# -----------------------------
# Reusable Function
# -----------------------------
def perform_drag_and_drop(driver):
    """
    Perform drag and drop operation using Action Chains
    """

    # Source element (White box)
    source = driver.find_element(By.ID, "draggable")

    # Target element (Yellow box)
    target = driver.find_element(By.ID, "droppable")

    # Create ActionChains object
    actions = ActionChains(driver)

    # Perform drag and drop
    actions.drag_and_drop(source, target).perform()


# -----------------------------
# Positive Test Case
# -----------------------------
@pytest.mark.positive
def test_drag_and_drop_success(driver):
    """
    Verify drag and drop operation works successfully
    """

    # Open target URL
    driver.get("https://jqueryui.com/droppable/")

    # Wait until iframe is loaded
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "demo-frame"))
    )

    # Switch to iframe
    switch_to_demo_frame(driver)

    # Perform drag and drop
    perform_drag_and_drop(driver)

    # Get dropped text
    dropped_text = driver.find_element(By.ID, "droppable").text

    # Validate successful operation
    assert dropped_text == "Dropped!", \
        "Drag and Drop operation failed"


# -----------------------------
# Negative Test Case
# -----------------------------
@pytest.mark.negative
def test_drag_and_drop_failure(driver):
    """
    Validate incorrect expected text
    """

    # Open target URL
    driver.get("https://jqueryui.com/droppable/")

    # Wait until iframe is loaded
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "demo-frame"))
    )

    # Switch to iframe
    switch_to_demo_frame(driver)

    # Perform drag and drop
    perform_drag_and_drop(driver)

    # Get dropped text
    dropped_text = driver.find_element(By.ID, "droppable").text

    # Negative validation
    assert dropped_text != "Drop Failed", \
        "Negative Test Case Passed"