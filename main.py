"""
Business Acquisition Analyzer
Author: Dawson Graditor (dgrad@udel.edu)

You enter the details of a business deal and the site estimates profit and debt
for each year. Then it works out the investor's return (MOIC and IRR) and gives
the deal a rating. This is a simple model for learning, not financial advice.

Things I used that we didnt cover in class:
  - "{:,.0f}".format(x) formats numbers (used in money, percent, multiple)
  - x ** (1 / n) gives the n-th root, which I use for IRR
  - Header, Table, Row, HorizontalRule, Text are Drafter components for
    titles, tables, buttons next to each other, lines, and text
  - Argument("deal_index", position) tells the route which deal the user
    clicked on
  - set_website_title changes the tab title and hide_debug_information
    hides Drafter's debug panel
  - add_website_css adds CSS (colors, spacing, rounded boxes) to every page,
    and classes="..." on Div, Span and Text lets the CSS style one part
  - Table(rows, header=[...]) makes the first row a real header row
  - Paragraph puts text on its own line so lines don't run together
  - RawHTML and add_website_js add the dark mode button. The switch happens
    in the browser with JavaScript, so it is instant and doesn't need to
    reload the page. localStorage remembers the choice next visit.
  - set_page_transition("fade", 0.15) makes pages fade in quickly
"""
from dataclasses import dataclass
from drafter import *
from bakery import assert_equal

set_site_information(
    author="dgrad@udel.edu (Dawson Graditor)",
    description="""Business Acquisition Analyzer: enter a deal's assumptions,
    see a year-by-year projection of profit and debt, and get the investor's
    MOIC, IRR, and a Strong Buy / Maybe / Pass rating. Compare saved deals
    to find the best one.""",
    sources=["Official Drafter documentation",
             "Claude (AI) was used to help write and explain the code. "
             "The full conversations are uploaded to this repository.",
             "CFI free LBO guides, for checking the finance logic"],
    planning=["week10_brainstorm.docx", "week11_design.docx",
             "week13_user_feedback.pdf", "week14_update.pdf"],
    links=["https://github.com/dgraditor07/business-acquisition-analyzer",
           "https://drive.google.com/file/d/1k5xQK408a99oqbsobdrl19py8WLIBAYi/view?usp=drive_link"]
)
hide_debug_information()
set_website_title("Business Acquisition Analyzer")
set_page_transition("fade", 0.15)

add_website_css("""
body {
    background-color: #f4f6f9;
    font-family: Arial, Helvetica, sans-serif;
    color: #1f2937;
}
body > div, .container {
    max-width: 900px;
    margin: 30px auto;
    background-color: white;
    padding: 30px 40px;
    border-radius: 12px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
}
h1 {
    color: #1e3a5f;
    border-bottom: 3px solid #2e7d32;
    padding-bottom: 10px;
}
h2 {
    color: #2e7d32;
}
h3 {
    color: #1e3a5f;
    margin-top: 25px;
    margin-bottom: 5px;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0;
}
th {
    background-color: #1e3a5f;
    color: white;
    padding: 10px;
    text-align: left;
}
td {
    padding: 8px 10px;
    border-bottom: 1px solid #e5e7eb;
}
tr:nth-child(even) {
    background-color: #f9fafb;
}
button, input[type="submit"] {
    background-color: #1e3a5f;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    margin: 4px;
    cursor: pointer;
}
button:hover, input[type="submit"]:hover {
    background-color: #2e7d32;
}
input[type="text"], select, textarea {
    width: 100%;
    padding: 8px;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    margin-bottom: 12px;
    box-sizing: border-box;
}
hr {
    border: none;
    border-top: 1px solid #e5e7eb;
    margin: 25px 0 15px 0;
}
""")

# Extra styles for the menu bar, rating colors, form sections, hints,
# the key-number boxes, the Help page, and dark mode.
add_website_css("""
[id="--drafter-initial-loading-white-screen"] {
    max-width: none;
    margin: 0;
    padding: 0;
    border-radius: 0;
    box-shadow: none;
}
body, body > div, input, select, textarea, th, td, tr, .navbar,
.form-section, .stat, .deal-card, .term, .takeaway, .badge {
    transition: background-color 0.2s ease, color 0.2s ease,
                border-color 0.2s ease;
}
@media (prefers-reduced-motion: reduce) {
    * { transition: none !important; }
}

/* Dark blue menu bar across the top of the card */
.navbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 4px;
    background-color: #1e3a5f;
    margin: -30px -40px 25px -40px;
    padding: 10px 30px;
    border-radius: 12px 12px 0 0;
}
.navbar button {
    background-color: transparent;
    font-weight: bold;
}
.navbar button:hover {
    background-color: rgba(255, 255, 255, 0.15);
}
.toggle-holder {
    margin-left: auto;
}
.theme-toggle {
    border: 1px solid rgba(255, 255, 255, 0.4) !important;
}
.show-dark { display: none; }

/* Colored rating labels */
.badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 999px;
    font-weight: bold;
    font-size: 0.9em;
}
.strong-buy { background-color: #dcfce7; color: #166534; }
.maybe { background-color: #fef9c3; color: #854d0e; }
.pass { background-color: #fee2e2; color: #991b1b; }
.rating-line { margin: 15px 0; }
.rating-line .badge { font-size: 1.25em; padding: 8px 20px; }
.muted { color: #6b7280; margin-left: 10px; }

/* Home page deal cards */
.deal-card {
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    padding: 2px 18px 10px 18px;
    margin: 14px 0;
}
.deal-numbers { margin-left: 10px; }

/* Add / Edit form */
.form-section {
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    padding: 5px 22px 10px 22px;
    margin: 20px 0;
    background-color: #fafbfc;
}
.field { margin: 16px 0; }
.field-label {
    display: block;
    font-weight: bold;
    margin-bottom: 6px;
}
.field input[type="text"], .field select, .field textarea {
    margin-bottom: 4px;
}
.hint {
    display: block;
    color: #6b7280;
    font-size: 0.88em;
    line-height: 1.4;
}

/* Results page */
.takeaway {
    display: block;
    font-size: 1.1em;
    line-height: 1.5;
    background-color: #eef6ee;
    border-left: 4px solid #2e7d32;
    border-radius: 6px;
    padding: 12px 16px;
}
.stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 12px;
    margin: 20px 0;
}
.stat {
    background-color: #f1f5f9;
    border-radius: 10px;
    padding: 14px 16px;
}
.stat-label {
    display: block;
    font-size: 0.85em;
    color: #6b7280;
}
.stat-value {
    display: block;
    font-size: 1.5em;
    font-weight: bold;
    color: #1e3a5f;
    margin-top: 4px;
}
.warning, .error-box {
    display: block;
    border-radius: 6px;
    padding: 10px 14px;
    margin: 10px 0;
}
.warning { background-color: #fff7ed; border-left: 4px solid #ea580c; }
.error-box { background-color: #fee2e2; border-left: 4px solid #dc2626; }
.fine-print { display: block; color: #6b7280; font-size: 0.85em; margin-top: 15px; }

/* Help page */
.term {
    border-bottom: 1px solid #e5e7eb;
    padding-bottom: 10px;
}

/* ---------- Dark mode ---------- */
html.dark-mode .show-dark { display: inline; }
html.dark-mode .show-light { display: none; }
html.dark-mode body { background-color: #0f172a; color: #e5e7eb; }
html.dark-mode .drafter-body-- { color: #e5e7eb; }
html.dark-mode body > div { background-color: #1e293b; box-shadow: 0 4px 16px rgba(0, 0, 0, 0.5); }
html.dark-mode [id="--drafter-initial-loading-white-screen"] { background-color: rgba(15, 23, 42, 0.8); }
html.dark-mode h1 { color: #93c5fd; border-bottom-color: #4ade80; }
html.dark-mode h2 { color: #4ade80; }
html.dark-mode h3 { color: #93c5fd; }
html.dark-mode .navbar { background-color: #0b1220; }
html.dark-mode button, html.dark-mode input[type="submit"] { background-color: #2b4a75; }
html.dark-mode button:hover, html.dark-mode input[type="submit"]:hover { background-color: #2e7d32; }
html.dark-mode .navbar button { background-color: transparent; }
html.dark-mode .navbar button:hover { background-color: rgba(255, 255, 255, 0.15); }
html.dark-mode th { background-color: #0f172a; }
html.dark-mode td { border-bottom-color: #334155; }
html.dark-mode tr:nth-child(even) { background-color: #243247; }
html.dark-mode input[type="text"], html.dark-mode select, html.dark-mode textarea {
    background-color: #0f172a;
    color: #e5e7eb;
    border-color: #475569;
}
html.dark-mode hr { border-top-color: #334155; }
html.dark-mode .deal-card, html.dark-mode .term { border-color: #334155; }
html.dark-mode .form-section { background-color: #172033; border-color: #334155; }
html.dark-mode .hint, html.dark-mode .muted, html.dark-mode .stat-label,
html.dark-mode .fine-print { color: #94a3b8; }
html.dark-mode .stat { background-color: #0f172a; }
html.dark-mode .stat-value { color: #93c5fd; }
html.dark-mode .takeaway { background-color: #14301c; }
html.dark-mode .warning { background-color: #3b2410; }
html.dark-mode .error-box { background-color: #3f1d1d; }
html.dark-mode .strong-buy { background-color: #14532d; color: #bbf7d0; }
html.dark-mode .maybe { background-color: #713f12; color: #fef08a; }
html.dark-mode .pass { background-color: #7f1d1d; color: #fecaca; }
""")

# Dark mode runs in the browser, so switching is instant with no page reload.
# It puts "dark-mode" on the page and saves the choice so it stays on.
add_website_js("""
(function () {
    var KEY = "baa-dark-mode";
    try {
        if (localStorage.getItem(KEY) === "on") {
            document.documentElement.classList.add("dark-mode");
        }
    } catch (error) {}
    document.addEventListener("click", function (event) {
        var button = event.target.closest(".theme-toggle");
        if (!button) {
            return;
        }
        event.preventDefault();
        event.stopPropagation();
        var isDark = document.documentElement.classList.toggle("dark-mode");
        try {
            localStorage.setItem(KEY, isDark ? "on" : "off");
        } catch (error) {}
    }, true);
})();
""")

# ---------- Global CONSTANTS (allowed; global variables are not) ----------
INDUSTRIES = ["HVAC", "Plumbing", "Cleaning", "Landscaping", "Med Spa",
              "Contractor", "Other"]
YEAR_OPTIONS = ["3", "5", "7"]
SORT_OPTIONS = ["IRR", "MOIC"]
MAYBE_RANGE = 0.05      # "Maybe" = within 5 percentage points below target
NO_DEAL_SELECTED = -1   # selected_index value meaning "no deal is open"
DEFAULT_TARGET_IRR = 0.20
DIGITS = "0123456789"
DARK_MODE_BUTTON = ('<button type="button" class="theme-toggle" '
                    'aria-label="Switch between light and dark mode">'
                    '<span class="show-light">&#127769; Dark mode</span>'
                    '<span class="show-dark">&#9728;&#65039; Light mode</span>'
                    '</button>')


# ---------- Dataclasses ----------
@dataclass
class Deal:
    """Holds the info for one business deal. Percentages are stored as decimals (20% = 0.20)."""
    name: str
    industry: str
    revenue: float
    ebitda: float
    purchase_price: float
    debt_percent: float
    interest_rate: float
    growth_rate: float
    exit_multiple: float
    years_held: int
    notes: str


@dataclass
class State:
    """Stuff the site needs to keep track of between pages.
    deals: the saved deals (updated when you save, edit, or delete one)
    selected_index: which deal is open (changes when you view, edit, or delete)
    target_irr: the return the user wants (changed by save_settings)
    sort_by: "IRR" or "MOIC" on the Compare page (changed by save_settings)
    error_message: what went wrong with the input, gets set or cleared when saving"""
    deals: list[Deal]
    selected_index: int
    target_irr: float
    sort_by: str
    error_message: str


# ---------- Math helpers ----------
def equity_invested(deal: Deal) -> float:
    """Figures out how much of the buyers own money goes into the deal."""
    return deal.purchase_price * (1 - deal.debt_percent)


def project_years(deal: Deal) -> list[list[float]]:
    """Makes one row for each year: [year, ebitda, interest, paid, debt left].
    Profit grows each year, then interest comes out and any cash left goes to the loan."""
    rows = []
    ebitda = deal.ebitda
    debt = deal.purchase_price * deal.debt_percent
    for year in range(1, deal.years_held + 1):
        ebitda = ebitda * (1 + deal.growth_rate)
        interest = debt * deal.interest_rate
        leftover_cash = ebitda - interest
        if leftover_cash > debt:
            # Only pay off what is left, so debt never goes below $0
            paid = debt
        else:
            # If leftover_cash is negative, "paid" is negative, which means
            # the unpaid interest gets added onto the debt
            paid = leftover_cash
        debt = debt - paid
        rows.append([year, ebitda, interest, paid, debt])
    return rows


def sale_price(deal: Deal) -> float:
    """Estimates the sale price using the last year's EBITDA times the exit multiple."""
    final_ebitda = project_years(deal)[-1][1]
    return final_ebitda * deal.exit_multiple


def exit_equity(deal: Deal) -> float:
    """Works out what the investor gets after the remaining debt comes out
    of the sale price. The lowest they can get back is $0."""
    debt_left = project_years(deal)[-1][4]
    leftover = sale_price(deal) - debt_left
    if leftover < 0:
        # The investor can lose their whole investment, but not more than that
        return 0.0
    return leftover


def calculate_moic(deal: Deal) -> float:
    """Gets MOIC by dividing the money you get back by what you put in."""
    return exit_equity(deal) / equity_invested(deal)


def calculate_irr(deal: Deal) -> float:
    """Works out the yearly return using MOIC ** (1 / years) - 1.
    If the investor gets nothing back it returns -1.0 for a total loss."""
    moic = calculate_moic(deal)
    if moic <= 0:
        return -1.0
    return moic ** (1 / deal.years_held) - 1


def rate_deal(irr: float, target_irr: float) -> str:
    """Picks "Strong Buy", "Maybe", or "Pass" based on how the IRR compares to the target."""
    if irr >= target_irr:
        return "Strong Buy"
    elif irr >= target_irr - MAYBE_RANGE:
        return "Maybe"
    return "Pass"


def deal_score(deal: Deal, sort_by: str) -> float:
    """Gets the IRR or MOIC depending on what the deals are ranked by."""
    if sort_by == "MOIC":
        return calculate_moic(deal)
    return calculate_irr(deal)


def find_best_index(deals: list[Deal], sort_by: str) -> int:
    """Finds the spot of the highest scoring deal, or NO_DEAL_SELECTED if theres none."""
    best_index = NO_DEAL_SELECTED
    best_score = 0.0
    for position in range(len(deals)):
        score = deal_score(deals[position], sort_by)
        if best_index == NO_DEAL_SELECTED or score > best_score:
            best_index = position
            best_score = score
    return best_index


# ---------- Formatting helpers ----------
def money(amount: float) -> str:
    """Shows a number in whole dollars with commas, like $1,234,567."""
    if amount < 0:
        # Put the minus sign before the $, so it shows -$10,000 not $-10,000
        return "-" + money(-amount)
    return "${:,.0f}".format(amount)


def percent(rate: float) -> str:
    """Turns a decimal into percent text, so 0.2346 shows up as 23.5%."""
    return "{:.1f}%".format(rate * 100)


def multiple(value: float) -> str:
    """Shows the MOIC with two decimal places and an x, like 3.83x."""
    return "{:.2f}x".format(value)


def as_input_text(value: float) -> str:
    """Turns a number into text for the form box so 5.0 shows up as "5"."""
    if value == int(value):
        return str(int(value))
    return str(round(value, 4))


def deal_takeaway(deal: Deal) -> str:
    """Sums up the whole deal in one plain-English sentence for the top of the Results page."""
    return ("You put in " + money(equity_invested(deal))
            + " of your own money and could get back about "
            + money(exit_equity(deal)) + " after " + str(deal.years_held)
            + " years, which is " + multiple(calculate_moic(deal))
            + " your money.")


# ---------- Input checking helpers ----------
def clean_number_text(text: str) -> str:
    """Takes out spaces, dollar signs, commas and percent signs from what was typed."""
    cleaned = ""
    for character in text:
        if character not in " $,%":
            cleaned = cleaned + character
    return cleaned


def is_number(text: str) -> bool:
    """Checks if the cleaned text is zero or a positive number, like "12" or "4.5"."""
    cleaned = clean_number_text(text)
    if cleaned == "" or cleaned == ".":
        return False
    dot_count = 0
    for character in cleaned:
        if character == ".":
            dot_count = dot_count + 1
        elif character not in DIGITS:
            return False
    return dot_count <= 1


def to_number(text: str) -> float:
    """Cleans up the text and converts it to a float."""
    return float(clean_number_text(text))


def check_deal_inputs(name: str, revenue: str, ebitda: str, price: str,
                      debt_percent: str, interest_rate: str,
                      growth_rate: str, exit_multiple: str) -> str:
    """Gives an error message for the first bad input, or "" if everything looks ok."""
    if name.strip() == "":
        return "Please give the deal a name."
    number_boxes = [["Revenue", revenue], ["EBITDA", ebitda],
                    ["Purchase price", price], ["Debt %", debt_percent],
                    ["Interest rate", interest_rate], ["Growth rate", growth_rate],
                    ["Exit multiple", exit_multiple]]
    for box in number_boxes:
        if not is_number(box[1]):
            return box[0] + " must be a positive number (no letters)."
    if to_number(price) <= 0 or to_number(ebitda) <= 0:
        return "Purchase price and EBITDA must be greater than 0."
    if to_number(exit_multiple) <= 0:
        return "Exit multiple must be greater than 0."
    if to_number(debt_percent) >= 100:
        return "Debt % must be less than 100 (you need some of your own money)."
    return ""


def build_deal(name: str, industry: str, revenue: str, ebitda: str,
               price: str, debt_percent: str, interest_rate: str,
               growth_rate: str, exit_multiple: str, years_held: str,
               notes: str) -> Deal:
    """Makes a Deal out of whats in the form. A percent like 60 gets stored as 0.60."""
    return Deal(name.strip(), industry, to_number(revenue), to_number(ebitda),
                to_number(price), to_number(debt_percent) / 100,
                to_number(interest_rate) / 100, to_number(growth_rate) / 100,
                to_number(exit_multiple), int(years_held), notes)


def deal_to_form_values(deal: Deal) -> list[str]:
    """Turns the saved deal values into text in the same order as the boxes on the form."""
    return [deal.name, deal.industry, as_input_text(deal.revenue),
            as_input_text(deal.ebitda), as_input_text(deal.purchase_price),
            as_input_text(deal.debt_percent * 100),
            as_input_text(deal.interest_rate * 100),
            as_input_text(deal.growth_rate * 100),
            as_input_text(deal.exit_multiple), str(deal.years_held),
            deal.notes]


def empty_form_values() -> list[str]:
    """Gives the form its starting values when adding a new deal."""
    return ["", "HVAC", "", "", "", "60", "8", "5", "5", "5", ""]


# ---------- Page-building helpers ----------
def rating_class(rating: str) -> str:
    """Picks the CSS class that colors a rating: green, yellow, or red."""
    if rating == "Strong Buy":
        return "badge strong-buy"
    elif rating == "Maybe":
        return "badge maybe"
    return "badge pass"


def rating_badge(rating: str) -> Span:
    """Makes a colored label for a rating, like a green Strong Buy."""
    return Span(rating, classes=rating_class(rating))


def stat_box(label: str, value: str) -> Div:
    """Makes one of the key-number boxes at the top of the Results page."""
    return Div(Span(label, classes="stat-label"),
               Span(value, classes="stat-value"), classes="stat")


def form_field(label: str, box: Component, hint: str) -> Div:
    """Puts a label, an input box, and a gray hint together so the form isn't squished."""
    return Div(Span(label, classes="field-label"), box,
               Span(hint, classes="hint"), classes="field")


def navigation_bar() -> list:
    """Puts together the buttons that go at the top of each page."""
    return [Div(Button("Home", index), Button("Add Deal", add_deal),
                Button("Compare", compare), Button("Settings", settings),
                Button("Help", help_page),
                RawHTML(DARK_MODE_BUTTON, classes="toggle-holder"),
                classes="navbar")]


def deal_form(state: State, title: str, submit_text: str, submit_route: str,
              values: list[str]) -> Page:
    """Builds the form for adding or editing a deal. submit_route is where the Save button goes."""
    content = [Header(title),
               Text("Fill in the three sections below. Every box has a gray "
                    "example under it, and the Help page explains each "
                    "term.", classes="hint")]
    if state.error_message != "":
        content.append(Text("Error: " + state.error_message,
                            classes="error-box"))
    content = content + [
        Div(Header("1. The Business", 3),
            form_field("Deal name", TextBox("name", values[0]),
                       "Any name that helps you remember it, like "
                       "Smith Plumbing."),
            form_field("Industry", SelectBox("industry", INDUSTRIES,
                                             values[1]),
                       "The kind of business you are looking at."),
            form_field("Yearly revenue ($)", TextBox("revenue", values[2]),
                       "All the money customers pay the business in one "
                       "year. Example: 2000000"),
            form_field("Yearly profit / EBITDA ($)",
                       TextBox("ebitda", values[3]),
                       "What the business keeps each year before loan "
                       "payments and taxes. Example: 400000"),
            classes="form-section"),
        Div(Header("2. Buying It", 3),
            form_field("Purchase price ($)", TextBox("price", values[4]),
                       "What you would pay for the whole business. "
                       "Example: 2000000"),
            form_field("Debt %", TextBox("debt_percent", values[5]),
                       "60 means the bank pays 60% and you pay 40%."),
            form_field("Loan interest rate %",
                       TextBox("interest_rate", values[6]),
                       "What the bank charges each year on the loan. "
                       "Example: 8"),
            classes="form-section"),
        Div(Header("3. Your Plan", 3),
            form_field("Yearly profit growth %",
                       TextBox("growth_rate", values[7]),
                       "How much more profit you expect each year. "
                       "Example: 5"),
            form_field("Exit multiple", TextBox("exit_multiple", values[8]),
                       "When you sell, sale price = last year's profit x "
                       "this number. Example: 5"),
            form_field("Years held", SelectBox("years_held", YEAR_OPTIONS,
                                               values[9]),
                       "How long you plan to own it before selling."),
            form_field("Notes", TextArea("notes", values[10]),
                       "Optional. Anything you want to remember about "
                       "this deal."),
            classes="form-section"),
        Button(submit_text, submit_route),
    ]
    return Page(state, navigation_bar() + content)


# ---------- Routes ----------
@route
def index(state: State) -> Page:
    """Shows the home page with each deal's IRR, MOIC, rating and buttons."""
    content = [Header("Business Acquisition Analyzer"),
               Paragraph("Enter a deal's assumptions to see the investor's "
                         "return."),
               Paragraph("Your target IRR: " + percent(state.target_irr))]
    if len(state.deals) == 0:
        content.append("No deals saved yet. Add one to get started!")
    for position in range(len(state.deals)):
        deal = state.deals[position]
        irr = calculate_irr(deal)
        content.append(Div(
            Header(deal.name + " (" + deal.industry + ")", 3),
            rating_badge(rate_deal(irr, state.target_irr)),
            Span("IRR " + percent(irr) + " | MOIC "
                 + multiple(calculate_moic(deal)), classes="deal-numbers"),
            Row(
                Button("View", view_results,
                       [Argument("deal_index", position)]),
                Button("Edit", edit_deal, [Argument("deal_index", position)]),
                Button("Delete", delete_deal,
                       [Argument("deal_index", position)])
            ),
            classes="deal-card"))
    content.append(Text("Educational estimate only, not financial advice.",
                        classes="fine-print"))
    return Page(state, navigation_bar() + content)


@route
def add_deal(state: State) -> Page:
    """Opens a fresh form where you can enter a new deal."""
    state.error_message = ""
    return deal_form(state, "Add a Deal", "Save Deal", "save_deal",
                     empty_form_values())


@route
def save_deal(state: State, name: str, industry: str, revenue: str,
              ebitda: str, price: str, debt_percent: str,
              interest_rate: str, growth_rate: str, exit_multiple: str,
              years_held: str, notes: str) -> Page:
    """Saves the new deal if the form checks out, otherwise it shows an error."""
    typed = [name, industry, revenue, ebitda, price, debt_percent,
             interest_rate, growth_rate, exit_multiple, years_held, notes]
    state.error_message = check_deal_inputs(name, revenue, ebitda, price,
                                            debt_percent, interest_rate,
                                            growth_rate, exit_multiple)
    if state.error_message != "":
        return deal_form(state, "Add a Deal", "Save Deal", "save_deal", typed)
    state.deals.append(build_deal(name, industry, revenue, ebitda, price,
                                  debt_percent, interest_rate, growth_rate,
                                  exit_multiple, years_held, notes))
    return view_results(state, len(state.deals) - 1)


@route
def view_results(state: State, deal_index: int) -> Page:
    """Shows the year by year numbers for one deal, plus its sale price, MOIC, IRR and rating."""
    state.selected_index = deal_index
    deal = state.deals[deal_index]
    table_rows = []
    warnings = []
    problem_years = ""
    for row in project_years(deal):
        table_rows.append([str(row[0]), money(row[1]), money(row[2]),
                           money(row[3]), money(row[4])])
        if row[2] > row[1]:
            if problem_years != "":
                problem_years = problem_years + ", "
            problem_years = problem_years + str(row[0])
    if problem_years != "":
        # One warning box for all the bad years, so the page isn't crowded
        warnings.append(Text("Warning: in year " + problem_years
                             + ", interest is bigger than profit, so "
                             + "the business can't cover its loan.",
                             classes="warning"))
    irr = calculate_irr(deal)
    margin = "N/A"
    if deal.revenue > 0:
        margin = percent(deal.ebitda / deal.revenue)
    # Most important first: rating, one-sentence takeaway, then 4 key numbers
    content = [
        Header("Results: " + deal.name),
        Div(rating_badge(rate_deal(irr, state.target_irr)),
            Span("Target IRR: " + percent(state.target_irr),
                 classes="muted"), classes="rating-line"),
        Text(deal_takeaway(deal), classes="takeaway"),
        Div(stat_box("Your money in", money(equity_invested(deal))),
            stat_box("Your money back", money(exit_equity(deal))),
            stat_box("MOIC (times your money)",
                     multiple(calculate_moic(deal))),
            stat_box("IRR (yearly return)", percent(irr)),
            classes="stats"),
    ]
    content = content + warnings
    # The full details come last for anyone who wants them
    content = content + [
        Header("Year-by-Year Details", 3),
        Paragraph("Industry: " + deal.industry + " | EBITDA margin: "
                  + margin),
        Paragraph("Loan amount: "
                  + money(deal.purchase_price * deal.debt_percent)
                  + " | Estimated sale price: " + money(sale_price(deal))),
        Table(table_rows, header=["Year", "EBITDA", "Interest", "Debt Paid",
                                  "Debt Left"]),
    ]
    if deal.notes != "":
        content.append(Paragraph("Notes: " + deal.notes))
    content.append(Button("Edit this deal", edit_deal,
                          [Argument("deal_index", deal_index)]))
    return Page(state, navigation_bar() + content)


@route
def edit_deal(state: State, deal_index: int) -> Page:
    """Opens the form with the deal's saved info already filled in."""
    state.selected_index = deal_index
    state.error_message = ""
    return deal_form(state, "Edit: " + state.deals[deal_index].name,
                     "Save Changes", "update_deal",
                     deal_to_form_values(state.deals[deal_index]))


@route
def update_deal(state: State, name: str, industry: str, revenue: str,
                ebitda: str, price: str, debt_percent: str,
                interest_rate: str, growth_rate: str, exit_multiple: str,
                years_held: str, notes: str) -> Page:
    """Checks the edited form and saves the changes to the open deal if everything looks ok."""
    typed = [name, industry, revenue, ebitda, price, debt_percent,
             interest_rate, growth_rate, exit_multiple, years_held, notes]
    state.error_message = check_deal_inputs(name, revenue, ebitda, price,
                                            debt_percent, interest_rate,
                                            growth_rate, exit_multiple)
    if state.error_message != "":
        return deal_form(state, "Edit Deal", "Save Changes", "update_deal",
                         typed)
    state.deals[state.selected_index] = build_deal(
        name, industry, revenue, ebitda, price, debt_percent, interest_rate,
        growth_rate, exit_multiple, years_held, notes)
    return view_results(state, state.selected_index)


@route
def delete_deal(state: State, deal_index: int) -> Page:
    """Removes the deal and adjusts selected_index if the open deal moved or was deleted."""
    state.deals.pop(deal_index)
    if state.selected_index == deal_index:
        state.selected_index = NO_DEAL_SELECTED
    elif state.selected_index > deal_index:
        # Every deal after the deleted one moved down one spot
        state.selected_index = state.selected_index - 1
    return index(state)


@route
def compare(state: State) -> Page:
    """Shows all the deals in a table and points out which one scores the highest."""
    content = [Header("Compare Deals"),
               "Ranking by: " + state.sort_by + " (change this in Settings)"]
    best_index = find_best_index(state.deals, state.sort_by)
    if best_index == NO_DEAL_SELECTED:
        content.append("No deals to compare yet.")
        return Page(state, navigation_bar() + content)
    rows = []
    for deal in state.deals:
        irr = calculate_irr(deal)
        rows.append([deal.name, deal.industry,
                     multiple(calculate_moic(deal)), percent(irr),
                     rating_badge(rate_deal(irr, state.target_irr))])
    content.append(Table(rows, header=["Deal", "Industry", "MOIC", "IRR",
                                       "Rating"]))
    content.append(Header("Best deal: " + state.deals[best_index].name, 2))
    content.append(Button("View best deal", view_results,
                          [Argument("deal_index", best_index)]))
    return Page(state, navigation_bar() + content)


@route
def settings(state: State) -> Page:
    """Shows the page where you can change the target IRR and what deals are ranked by."""
    content = [Header("Settings")]
    if state.error_message != "":
        content.append(Text("Error: " + state.error_message,
                            classes="error-box"))
    content = content + [
        form_field("Target IRR %",
                   TextBox("target_irr", as_input_text(state.target_irr * 100)),
                   "The yearly return you want. Deals at or above it get "
                   "Strong Buy. Example: 20"),
        form_field("Rank deals on the Compare page by",
                   SelectBox("sort_by", SORT_OPTIONS, state.sort_by),
                   "IRR = yearly return. MOIC = how many times your money "
                   "grows."),
        Button("Save Settings", save_settings),
    ]
    return Page(state, navigation_bar() + content)


@route
def save_settings(state: State, target_irr: str, sort_by: str) -> Page:
    """Saves the target IRR and sort order, or shows an error if the target isnt valid."""
    if not is_number(target_irr) or to_number(target_irr) > 100:
        state.error_message = "Target IRR must be a number from 0 to 100."
        return settings(state)
    state.error_message = ""
    state.target_irr = to_number(target_irr) / 100
    state.sort_by = sort_by
    return index(state)


@route
def help_page(state: State) -> Page:
    """Explains every business term on the site in plain English."""
    terms = [
        ["Revenue", "All the money customers pay the business in a year."],
        ["EBITDA (profit)", "What the business keeps each year after paying "
         "its normal bills, but before loan payments and taxes."],
        ["Purchase price", "What you pay to buy the whole business."],
        ["Debt %", "How much of the price is paid with a bank loan. 60 means "
         "the bank pays 60% and you pay 40% with your own money."],
        ["Interest rate", "What the bank charges each year for the loan. "
         "8% on a $1,000,000 loan is $80,000 a year."],
        ["Growth rate", "How much more profit the business makes each year. "
         "5% means $100,000 of profit becomes $105,000 next year."],
        ["Exit multiple", "How the sale price is guessed when you sell. If "
         "profit is $500,000 and the multiple is 5, it sells for "
         "$2,500,000."],
        ["Equity (your money in)", "The part of the price you pay yourself, "
         "not borrowed."],
        ["MOIC", "Multiple on invested capital: how many times your money "
         "grows. 3.00x means every $1 you put in became $3."],
        ["IRR", "Internal rate of return: how fast your money grew each "
         "year, on average. Higher is better."],
        ["Target IRR", "The yearly return you want. You can change it on the "
         "Settings page."],
        ["Ratings", "Strong Buy (green) means the IRR meets your target. "
         "Maybe (yellow) means it is within 5 points below. Pass (red) "
         "means it is further below."],
    ]
    content = [Header("Help: What Do These Words Mean?"),
               "Here is what each business term on this site means."]
    for term in terms:
        content.append(Div(Header(term[0], 3), term[1], classes="term"))
    return Page(state, navigation_bar() + content)


# ---------- Sample data (functions, so there are no global variables) ----------
def make_sample_deals() -> list[Deal]:
    """Makes three example deals with one of each rating, Strong Buy, Maybe and Pass."""
    return [
        Deal("Frederick Heating Co", "HVAC", 2000000, 400000, 2000000,
             0.60, 0.08, 0.05, 6, 5, "Strong local reputation"),
        Deal("Sparkle Cleaners", "Cleaning", 800000, 120000, 600000,
             0.70, 0.10, 0.00, 3.2, 5, "Owner wants to retire"),
        Deal("Overpriced Plumbing", "Plumbing", 1500000, 150000, 2000000,
             0.80, 0.10, 0.00, 4, 5, "Asking price looks too high"),
    ]


def make_test_state() -> State:
    """Sets up a fresh State with the sample deals so the tests can use it."""
    return State(make_sample_deals(), NO_DEAL_SELECTED, DEFAULT_TARGET_IRR,
                 "IRR", "")


def make_selected_state(selected: int) -> State:
    """Makes a test State with the deal at the given index already open."""
    return State(make_sample_deals(), selected, DEFAULT_TARGET_IRR, "IRR", "")


def sample_hvac_deal() -> Deal:
    """Grabs the Frederick Heating Co deal to use in the tests."""
    return make_sample_deals()[0]


# ---------- Unit tests: helpers ----------
# Year 1 checked by hand and in Excel for Frederick Heating Co:
# debt 1,200,000, EBITDA 420,000, interest 96,000, debt left 876,000
assert_equal(equity_invested(sample_hvac_deal()), 800000.0)
assert_equal(project_years(sample_hvac_deal())[0],
             [1, 420000.0, 96000.0, 324000.0, 876000.0])
assert_equal(len(project_years(sample_hvac_deal())), 5)
assert_equal(round(calculate_moic(sample_hvac_deal()), 2), 3.83)
assert_equal(round(calculate_irr(sample_hvac_deal()), 3), 0.308)
assert_equal(rate_deal(0.25, 0.20), "Strong Buy")
assert_equal(rate_deal(0.17, 0.20), "Maybe")
assert_equal(rate_deal(0.10, 0.20), "Pass")
assert_equal(rate_deal(calculate_irr(make_sample_deals()[2]), 0.20), "Pass")
assert_equal(exit_equity(make_sample_deals()[2]), 0.0)
assert_equal(find_best_index(make_sample_deals(), "IRR"), 0)
assert_equal(find_best_index([], "IRR"), NO_DEAL_SELECTED)
assert_equal(money(1234567.4), "$1,234,567")
assert_equal(money(-10000), "-$10,000")
assert_equal(percent(0.2346), "23.5%")
assert_equal(multiple(3.834), "3.83x")
assert_equal(as_input_text(5.0), "5")
assert_equal(clean_number_text("$1,000"), "1000")
assert_equal(is_number("4.5"), True)
assert_equal(is_number("abc"), False)
assert_equal(is_number(""), False)
assert_equal(is_number("-5"), False)
assert_equal(is_number("1.2.3"), False)
assert_equal(check_deal_inputs("A", "1", "1", "1", "50", "8", "5", "5"), "")
assert_equal(check_deal_inputs(" ", "1", "1", "1", "50", "8", "5", "5"),
             "Please give the deal a name.")
assert_equal(check_deal_inputs("A", "1", "1", "1", "100", "8", "5", "5"),
             "Debt % must be less than 100 (you need some of your own money).")
assert_equal(build_deal("A", "HVAC", "100", "50", "200", "60", "8", "5", "4",
                        "3", "").debt_percent, 0.6)

# ---------- Unit tests: new helpers ----------
assert_equal(deal_takeaway(sample_hvac_deal()),
             "You put in $800,000 of your own money and could get back "
             "about $3,063,076 after 5 years, which is 3.83x your money.")
assert_equal(rating_class("Strong Buy"), "badge strong-buy")
assert_equal(rating_class("Maybe"), "badge maybe")
assert_equal(rating_class("Pass"), "badge pass")
assert_equal(rating_badge("Maybe"), Span("Maybe", classes="badge maybe"))
assert_equal(stat_box("MOIC", "3.83x"),
             Div(Span("MOIC", classes="stat-label"),
                 Span("3.83x", classes="stat-value"), classes="stat"))
assert_equal(form_field("Debt %", TextBox("debt_percent", "60"),
                        "60 means the bank pays 60% and you pay 40%."),
             Div(Span("Debt %", classes="field-label"),
                 TextBox("debt_percent", "60"),
                 Span("60 means the bank pays 60% and you pay 40%.",
                      classes="hint"), classes="field"))
assert_equal(len(navigation_bar()), 1)

# ---------- Unit tests: routes (at least one per route) ----------
assert_equal("No deals saved yet. Add one to get started!" in index(
    State([], NO_DEAL_SELECTED, 0.20, "IRR", "")).content, True)
assert_equal(add_deal(make_test_state()).state.error_message, "")
assert_equal(len(save_deal(make_test_state(), "New Co", "HVAC", "500000",
                           "100000", "400000", "50", "8", "5", "5", "5",
                           "").state.deals), 4)
assert_equal(save_deal(make_test_state(), "New Co", "HVAC", "abc", "100000",
                       "400000", "50", "8", "5", "5", "5",
                       "").state.error_message,
             "Revenue must be a positive number (no letters).")
assert_equal(view_results(make_test_state(), 1).state.selected_index, 1)
assert_equal(Text(deal_takeaway(sample_hvac_deal()), classes="takeaway") in
             view_results(make_test_state(), 0).content, True)
assert_equal(Text("Warning: in year 1, 2, 3, 4, 5, interest is bigger than "
                  "profit, so the business can't cover its loan.",
                  classes="warning") in
             view_results(make_test_state(), 2).content, True)
assert_equal(edit_deal(make_test_state(), 2).state.selected_index, 2)
assert_equal(update_deal(make_selected_state(0), "Renamed Co", "HVAC",
                         "2000000", "400000", "2000000", "60", "8", "5",
                         "6", "5", "").state.deals[0].name, "Renamed Co")
assert_equal(delete_deal(make_selected_state(2), 0).state.selected_index, 1)
assert_equal(len(delete_deal(make_test_state(), 0).state.deals), 2)
assert_equal(Header("Best deal: Frederick Heating Co", 2) in
             compare(make_test_state()).content, True)
assert_equal("No deals to compare yet." in compare(
    State([], NO_DEAL_SELECTED, 0.20, "IRR", "")).content, True)
assert_equal(settings(make_test_state()).state.sort_by, "IRR")
assert_equal(save_settings(make_test_state(), "15", "MOIC").state.target_irr,
             0.15)
assert_equal(save_settings(make_test_state(), "lots", "IRR").state.error_message,
             "Target IRR must be a number from 0 to 100.")
assert_equal(Header("Help: What Do These Words Mean?") in
             help_page(make_test_state()).content, True)
assert_equal(len(help_page(make_test_state()).content), 15)

start_server(make_test_state())
