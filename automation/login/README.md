# Login and logout tests

[Automated tests](./tests/test_login.py) · [Manual test cases](../../test-cases/login.md)

## Notes

I ran into a couple of interesting problems while writing these tests.

### 1. Duplicate error messages

- When I tried to find "Your password is invalid!" by text, Playwright found two matches. At first I thought I'd picked the wrong locator.
- Then I noticed that the [login page](https://practicetestautomation.com/practice-test-login/) has example test cases right below the form. One of them contains the exact same message.
- So I used `page.locator("#error")` to find the error box and `to_have_text()` to check the message inside it.

### 2. Error: Success!

- Once all five tests passed, I asked AI to review them. That's how I found out two of them could pass without clicking "Submit".
- I commented out the click in tests 3 and 4 to see for myself. Both still passed, one with empty fields and the other with an invalid username.
- It turns out "Your username is invalid!" is already there when the page loads. The site hides it with `opacity: 0`, but Playwright still considers it visible. So even checking the text and the URL didn't help.
- I kept those checks and added `expect(error).not_to_have_css("opacity", "0")` alongside `to_be_visible()`. Now if I skip "Submit", both tests fail.
