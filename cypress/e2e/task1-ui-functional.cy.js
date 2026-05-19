describe('Task 1 - UI Test Suite Functional Testing', () => {
  it('Login Test 1: logs in with valid credentials and lands on the inventory page', () => {
    cy.visit('/');
    cy.get('[data-test="username"]').type('standard_user');
    cy.get('[data-test="password"]').type('secret_sauce');
    cy.get('[data-test="login-button"]').click();

    cy.url().should('include', '/inventory.html');
    cy.get('[data-test="title"]').should('have.text', 'Products');
  });

  it('Login Test 2: shows an error message for an incorrect password', () => {
    cy.visit('/');
    cy.get('[data-test="username"]').type('standard_user');
    cy.get('[data-test="password"]').type('wrong_password');
    cy.get('[data-test="login-button"]').click();

    cy.get('[data-test="error"]')
      .should('be.visible')
      .and('contain.text', 'Username and password do not match');
  });

  it('Login Test 3: validates empty username and password fields', () => {
    cy.visit('/');
    cy.get('[data-test="login-button"]').click();

    cy.get('[data-test="error"]')
      .should('be.visible')
      .and('contain.text', 'Username is required');
  });

  it('Navigation Test 1: opens the All Items link from the menu', () => {
    cy.visit('/');
    cy.login();
    cy.get('[data-test="shopping-cart-link"]').click();
    cy.url().should('include', '/cart.html');

    cy.get('#react-burger-menu-btn').click();
    cy.get('[data-test="inventory-sidebar-link"]')
      .should('be.visible')
      .and('have.attr', 'href', '#');
    cy.get('[data-test="inventory-sidebar-link"]').click();

    cy.url().should('include', '/inventory.html');
    cy.get('[data-test="title"]').should('have.text', 'Products');
  });

  it('Navigation Test 2: visits inventory and cart pages in sequence', () => {
    cy.visit('/');
    cy.login();
    cy.url().should('include', '/inventory.html');
    cy.get('[data-test="title"]').should('have.text', 'Products');

    cy.get('[data-test="shopping-cart-link"]').click();
    cy.url().should('include', '/cart.html');
    cy.get('[data-test="title"]').should('have.text', 'Your Cart');
  });

  it('Form Test 1: fills checkout information form and reaches overview page', () => {
    cy.visit('/');
    cy.login();
    cy.get('[data-test="add-to-cart-sauce-labs-backpack"]').click();
    cy.get('[data-test="shopping-cart-link"]').click();
    cy.get('[data-test="checkout"]').click();

    cy.get('[data-test="firstName"]').type('M Waqar');
    cy.get('[data-test="lastName"]').type('Ul Mulk');
    cy.get('[data-test="postalCode"]').type('54000');
    cy.get('[data-test="continue"]').click();

    cy.url().should('include', '/checkout-step-two.html');
    cy.get('[data-test="title"]').should('have.text', 'Checkout: Overview');
  });
});
