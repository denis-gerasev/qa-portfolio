# Login and logout test suite

**Product:** [Practice Test Automation — Test Login](https://practicetestautomation.com/practice-test-login/)  
**Scope:** Login validation and logout  
**Execution date:** 2026-12-01  
**Environment:** Debian, Google Chrome 158.0.8127.88

Successful login and invalid-credential cases follow the site's documented examples. Empty-field and logout expectations are defined for this suite. Credentials are public demo data.

## TC-LOGIN-001 — Verify login with valid credentials

**Test type:** Positive

**Preconditions:** User is logged out and the practice login page is open.

**Test data:** Username "student"; password "Password123".

**Steps:**

1. Enter the specified username in the "Username" field
2. Enter the specified password in the "Password" field
3. Click "Submit"

**Expected result:**

- User is redirected to a URL containing "/logged-in-successfully/".
- A success message is displayed.
- A "Log out" button is visible.

**Actual result:** Matches expected result.  
**Status:** Passed

## TC-LOGIN-002 — Verify login is rejected with an incorrect password

**Test type:** Negative

**Preconditions:** User is logged out and the practice login page is open.

**Test data:** Username "student"; password "Password124".

**Steps:**

1. Enter the specified username in the "Username" field
2. Enter the specified password in the "Password" field
3. Click "Submit"

**Expected result:**

- Login is unsuccessful; the user remains on the login page.
- Error message: "Your password is invalid!"

**Actual result:** Matches expected result.  
**Status:** Passed

## TC-LOGIN-003 — Verify login is rejected with both fields empty

**Test type:** Negative

**Preconditions:** User is logged out and the practice login page is open.

**Test data:** Both fields blank.

**Steps:**

1. Leave "Username" and "Password" empty
2. Click "Submit"

**Expected result:**

- Login is unsuccessful; the user remains on the login page.
- A validation or error message is displayed.

**Actual result:** Login was rejected. The message "Your username is invalid!" was displayed.  
**Status:** Passed

## TC-LOGIN-004 — Verify login is rejected with an incorrect username

**Test type:** Negative

**Preconditions:** User is logged out and the practice login page is open.

**Test data:** Username "student1"; password "Password123".

**Steps:**

1. Enter the specified username in the "Username" field
2. Enter the specified password in the "Password" field
3. Click "Submit"

**Expected result:**

- Login is unsuccessful; the user remains on the login page.
- Error message: "Your username is invalid!"

**Actual result:** Matches expected result.  
**Status:** Passed

## TC-LOGIN-005 — Verify logout succeeds

**Test type:** Positive

**Preconditions:** User is logged in and the successful login page is open.

**Test data:** None.

**Steps:**

1. Click "Log out"

**Expected result:**

- User is returned to the login page.
- Login form is displayed.

**Actual result:** Matches expected result.  
**Status:** Passed
