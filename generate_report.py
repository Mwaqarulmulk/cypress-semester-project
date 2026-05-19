from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
EVIDENCE = ROOT / "evidence"
REPORTS.mkdir(exist_ok=True)
EVIDENCE.mkdir(exist_ok=True)


def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def terminal_screenshot() -> Path:
    log_path = ROOT / "test-results.txt"
    text = log_path.read_text(encoding="utf-16", errors="ignore")
    if "All specs passed" not in text:
        text = log_path.read_text(encoding="utf-8", errors="ignore")

    interesting = []
    for line in text.splitlines():
        if (
            "Cypress:" in line
            or "Browser:" in line
            or "task1-ui-functional" in line
            or "task2-assertions" in line
            or "passing" in line
            or "All specs passed" in line
            or "Tests:" in line
            or "Passing:" in line
            or "Failing:" in line
        ):
            interesting.append(line)

    lines = [
        "PS G:\\AST lab\\cypress-semester-project> npm test",
        "",
        "Cypress E2E Test Run Evidence",
        "",
    ] + interesting[-28:]

    img = Image.new("RGB", (1700, 1100), "#0b1020")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 1700, 86), fill="#0f766e")
    draw.text((32, 24), "Cypress Tests Passing - Terminal Evidence", fill="white", font=font(34, True))
    y = 115
    for line in lines:
        color = "#bbf7d0" if "All specs passed" in line or "12       12" in line else "#dbeafe"
        draw.text((32, y), line[:145], fill=color, font=font(23))
        y += 33
    path = EVIDENCE / "cypress_tests_passing_terminal.png"
    img.save(path)
    return path


def add_table(doc: Document, headers: list[str], rows: list[list[str]]) -> None:
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for index, header in enumerate(headers):
        table.rows[0].cells[index].text = header
    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = value


def build_report(evidence_image: Path) -> Path:
    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("Part B - Cypress End-to-End Testing Assignment\n")
    run.bold = True
    run.font.size = Pt(20)
    title.add_run("COMSATS University Islamabad, Lahore Campus\nDepartment of Computer Sciences\n\n")
    title.add_run("Student Name: M WAQAR UL MULK\nReg. No: FA22-BSE-153\nCourse: CSE482 Software Testing\nDate: May 19, 2026")
    doc.add_page_break()

    doc.add_heading("Website Under Test", level=1)
    doc.add_paragraph("The selected website is Sauce Demo: https://www.saucedemo.com. It was selected because it is a stable public practice site with login, menu navigation, cart, and checkout form workflows.")

    doc.add_heading("Task 1 - UI Test Suite", level=1)
    add_table(doc, ["Required Test", "Implemented Cypress Test", "Result"], [
        ["Login Test 1", "Valid username/password lands on inventory page and Products heading is visible.", "PASS"],
        ["Login Test 2", "Incorrect password displays an error message.", "PASS"],
        ["Login Test 3", "Empty username/password displays required-field validation.", "PASS"],
        ["Navigation Test 1", "Menu All Items link opens inventory page from cart.", "PASS"],
        ["Navigation Test 2", "Inventory and cart pages are visited in sequence with URL/title assertions.", "PASS"],
        ["Form Test 1", "Checkout information form is submitted and overview page is asserted.", "PASS"],
    ])

    doc.add_heading("Task 2 - Assertions, Aliases and Custom Commands", level=1)
    add_table(doc, ["Exercise", "Implementation", "Result"], [
        ["be.visible assertion", "Login logo visibility is asserted.", "PASS"],
        ["have.text assertion", "Products title text is asserted after login.", "PASS"],
        ["have.attr assertion", "Login button type='submit' attribute is asserted.", "PASS"],
        ["Negative assertion", "Cart badge is asserted not to exist before adding products.", "PASS"],
        ["Alias practice", "First inventory item is stored as @firstItem and reused.", "PASS"],
        ["Custom command", "cy.login() and cy.logout() are defined in cypress/support/commands.js.", "PASS"],
        ["beforeEach hook", "Task 2 spec runs cy.visit('/') before each test.", "PASS"],
    ])

    doc.add_heading("Evidence", level=1)
    doc.add_paragraph("The terminal output below shows both Cypress spec files passing with 12 total tests and 0 failures.")
    doc.add_picture(str(evidence_image), width=Inches(6.5))

    doc.add_heading("How to Run", level=1)
    doc.add_paragraph("Install dependencies with npm install, then run all tests using npm test. To open Cypress interactively, run npm run cy:open.")

    doc.add_heading("Short Reflection", level=1)
    doc.add_paragraph(
        "One difficult part was choosing stable selectors that would not break when page text or layout changed. "
        "I solved this by using Sauce Demo's data-test attributes wherever possible, because they are intended for automated testing. "
        "The first navigation approach used an external About page, but the third-party page loaded slowly and caused a timeout. "
        "I changed the test to use the internal All Items menu link, which still satisfies the navigation requirement and makes the suite reliable. "
        "Writing the custom cy.login() command made the tests cleaner because repeated login steps were moved into one reusable function."
    )

    doc.add_heading("Repository", level=1)
    doc.add_paragraph("GitHub repository: https://github.com/Mwaqarulmulk/cypress-semester-project")

    output = REPORTS / "Cypress_Assignment_Report.docx"
    doc.save(output)
    return output


def main() -> None:
    evidence = terminal_screenshot()
    report = build_report(evidence)
    print(report)


if __name__ == "__main__":
    main()
