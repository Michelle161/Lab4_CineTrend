import unittest
import sys
from tests import random_tests


def run_all_tests(NUM_RANDOM_TESTS=10): 
  # Set number of random tests to run 
  random_tests.NUM_RANDOM_TESTS = NUM_RANDOM_TESTS
  # Find all test files inside the test folder
  loader = unittest.TestLoader()
  test_suite = loader.discover(
    start_dir = "tests", 
    pattern = "*_tests.py", 
    top_level_dir="."
  )

  # Run the tests
  runner = unittest.TextTestRunner(verbosity=2)
  results = runner.run(test_suite)

  # Calculate test statistic percentage
  # Pass Percentage = test ran / passed tests
  total_tests = results.testsRun
  # Caluclate if expected result isnt met
  failed_tests = len(results.failures)
  #Caluclate if something went wrong in the test
  error_tests = len(results.errors)

  passed_tests = total_tests - failed_tests - error_tests

  if total_tests > 0: 
    pass_percentage = (passed_tests / total_tests) * 100
  else: 
    pass_percentage = 0

  print("-----------------------------")
  print("\tTest Summary")
  print("-----------------------------")
  print("Total tests: ", total_tests)
  print("Passed tests: ", passed_tests)
  print("Failed tests: ", failed_tests)
  print("Errors in tests: ", error_tests)
  print("Pass percentage: ", round(pass_percentage, 2), "%")
  print("------------------------------")

  return results.wasSuccessful()

if __name__ == "__main__": 
  NUM_RANDOM_TESTS = 10

  #Check if user entered a number
  if len(sys.argv) > 1: 
    try: 
      NUM_RANDOM_TESTS = int(sys.argv[1])
      if NUM_RANDOM_TESTS <=0: 
        print("Please enter a number greater than zero.")
        sys.exit(1)
    except ValueError: 
      print("Please enter a valid numer.")
      sys.exit(1)

  run_all_tests(NUM_RANDOM_TESTS)