### Notes: 
I encountered several interesting problems while making this automation.
### 1. Error message duplicate
* When writing a test for the failed login attempt I was running into the locator errors, I thought that I'm using a wrong type of it. But turned out the page has an example test cases below, which contained the same error messages, meaning I had to specify it somehow.
* I took `page.locator("#error")` as the baseline and then added a specification `.to_have_text("Your username is invalid!")`. 
* And that successfully separated the example text from the actual error message
### 2.  Error: Success!
* So when I finished and everything seemed to work correctly I gave it to AI to check. And turned out that this site uses the CSS opacity to hide and display the error messages. Meaning that they're always present on the page even if you don't click the "Submit" button.
*