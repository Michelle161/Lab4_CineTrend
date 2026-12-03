import unittest
from modules.application import display_trends
from unittest.mock import patch
from modules.application import admin_login, display_trends, search_menu
from modules.application import admin_login, display_trends, search_menu, main_menu

#Test for application menu and user. input
class TestApplication(unittest.TestCase): 
  #Test searching for a title through search menu 
  @patch("modules.application.search_catalog")
  @patch("builtins.input", side_effect=["1", "Naruto", "7"])
  def test_search_menu_titles(self, mock_input, mock_search): 
    #Create a fake search result 
    mock_search.return_value = [
      {
      "title": "Naruto", 
      "type": "TV Show", 
      "release_year": 2002
      }
    ]

    #Use a placeholder catalog since search function is mocked
    test_catalog = object()

    #Run the search menu 
    search_menu(test_catalog)

    # Check that title search was called w correct information
    mock_search.assert_called_once_with(test_catalog, title="Naruto")

  #test what happens when empty search as input
  @patch("modules.application.search_catalog")
  @patch("builtins.input", side_effect=["1", "", "7"])
  def test_search_menu_empty_input(self, mock_input, mock_search): 
   
    #Use a placeholder catalog
    test_catalog = object()

    #Run the search menu 
    search_menu(test_catalog)

    # Check that title search was called w correct information
    mock_search.assert_not_called()

  #test what happens when invlaid menu option is input
  @patch("modules.application.search_catalog")
  @patch("builtins.input", side_effect=["99", "7"])
  def test_search_menu_invalid_input(self, mock_input, mock_search): 
   
    #Use a placeholder catalog
    test_catalog = object()

    #Run the search menu 
    search_menu(test_catalog)

    # Check that title search was called w correct information
    mock_search.assert_not_called()

  #test what happens when user enters letters instead of year 
  @patch("modules.application.search_catalog")
  @patch("builtins.input", side_effect=["5","hello", "7"])
  def test_search_menu_invalid_year(self, mock_input, mock_search): 
       
    #Use a placeholder catalog
    test_catalog = object()
    
    #Run the search menu 
    search_menu(test_catalog)
    
    #Check that no search was performed
    mock_search.assert_not_called()

  #Test signing out from the main menu 
  @patch ("builtins.input", side_effect=["5"])
  @patch("builtins.print")
  def test_main_menu_sign_out(self, mock_print, mock_input): 

    #Run main menu 
    main_menu()

    #Check if sign out message was displayed
    mock_print.assert_any_call("\nYou are now signed out.\n")

    #Tests displaying empty trends
  def test_display_trends_empty(self): 
    with patch("builtins.print") as mock_print: 
      display_trends("Most Watched Genres: ", {})

      mock_print.assert_any_call("No viewing history found for this time period.")

  #test displaying trends from most to least watched
  def test_display_trends_sorted(self): 
    trends = { 
      "Comedy": 2, 
      "Action": 5, 
      "Anime": 3
    }

    with patch ("builtins.print") as mock_print: 
      display_trends("Most Watched Genres:", trends)

    printed_output = [ " ".join (str(value) for value in call.args)
                      for call in mock_print.call_args_list
    ]
    self.assertLess(
      printed_output.index("Action - 5"), 
      printed_output.index("Anime - 3")
    )
