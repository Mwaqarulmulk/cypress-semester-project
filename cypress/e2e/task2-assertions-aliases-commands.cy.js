describe('Task 2 - Assertions, Aliases and Custom Commands', () => {
  beforeEach(() => {
    cy.visit('/');
  });

  it('uses be.visible assertion on the login logo', () => {
    cy.get('.login_logo').should('be.visible');
  });

  it('uses have.text assertion on the products page title after custom login', () => {
    cy.login();
    cy.get('[data-test="title"]').should('have.text', 'Products');
  });

  it('uses have.attr assertion on the login button input type', () => {
    cy.get('[data-test="login-button"]').should('have.attr', 'type', 'submit');
  });

  it('uses a negative assertion for a cart badge before adding products', () => {
    cy.login();
    cy.get('[data-test="shopping-cart-badge"]').should('not.exist');
  });

  it('uses an alias to save and reuse an inventory item', () => {
    cy.login();
    cy.get('[data-test="inventory-item"]').first().as('firstItem');
    cy.get('@firstItem').should('be.visible');
    cy.get('@firstItem').contains('Add to cart').click();
    cy.get('[data-test="shopping-cart-badge"]').should('have.text', '1');
  });

  it('uses custom login and logout commands', () => {
    cy.login();
    cy.get('[data-test="title"]').should('have.text', 'Products');
    cy.logout();
    cy.url().should('include', '/');
    cy.get('[data-test="login-button"]').should('be.visible');
  });
});
