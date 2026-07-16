Feature: Login
  As a user
  I want to log in to the secure area
  So that I can access protected content

  Scenario: Successful login
    Given I open the login page
    When I log in with username "tomsmith" and password "SuperSecretPassword!"
    Then I should see the success message "You logged into a secure area!"
