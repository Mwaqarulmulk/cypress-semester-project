# Cypress Semester Project

Student: **M WAQAR UL MULK**  
Roll No: **FA22-BSE-153**  
Course: **CSE482 Software Testing**

## Website Under Test

This Cypress project tests [Sauce Demo](https://www.saucedemo.com), a public practice web application for login, shopping cart, menu navigation, and checkout workflows.

## How To Run

Install dependencies:

```powershell
npm install
```

Run all tests headlessly:

```powershell
npm test
```

Open Cypress interactive mode:

```powershell
npm run cy:open
```

Run a single spec:

```powershell
npx cypress run --spec "cypress/e2e/task1-ui-functional.cy.js"
npx cypress run --spec "cypress/e2e/task2-assertions-aliases-commands.cy.js"
```

## Task 1 - UI Test Suite

File: `cypress/e2e/task1-ui-functional.cy.js`

Covered test cases:

- Login Test 1: valid username and password, then assert inventory/home page.
- Login Test 2: incorrect password, then assert visible error message.
- Login Test 3: empty fields, then assert validation error.
- Navigation Test 1: menu About link opens the expected external page.
- Navigation Test 2: inventory page then cart page, with URL/title assertions.
- Form Test 1: checkout information form submission reaches checkout overview.

## Task 2 - Assertions, Aliases and Custom Commands

File: `cypress/e2e/task2-assertions-aliases-commands.cy.js`

Covered exercises:

- `should('be.visible')` assertion on the login logo.
- `should('have.text', 'Products')` assertion on the products page title.
- `should('have.attr', 'type', 'submit')` assertion on the login button.
- Negative assertion using `should('not.exist')` for the cart badge.
- Alias practice using `.as('firstItem')` and `cy.get('@firstItem')`.
- Custom command practice using `cy.login()` and `cy.logout()`.
- `beforeEach()` hook to visit the site before every Task 2 test.

Custom commands are defined in `cypress/support/commands.js`.

## Short Reflection

One difficult part was choosing stable selectors that would not break when page text or layout changed. I solved this by using Sauce Demo's `data-test` attributes wherever possible, because they are intended for automated testing. The external About link also required extra care because it leaves the original website and opens the Sauce Labs domain. I handled that by using `cy.origin()` for assertions on the external domain. Writing the custom `cy.login()` command made the tests cleaner because repeated login steps were moved into one reusable function.
