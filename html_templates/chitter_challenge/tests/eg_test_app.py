from playwright.sync_api import Page, expect

# Tests for your routes go here

# === Example Code Below ===

"""
We can get an emoji from the /emoji page
"""
def test_get_emoji(page, test_web_address): # Note new parameters
    # We load a virtual browser and navigate to the /emoji page
    page.goto(f"http://{test_web_address}/emoji")

    # We look at the <strong> tag
    strong_tag = page.locator("strong")

    # We assert that it has the text ":)"
    expect(strong_tag).to_have_text(":)")


"""
We can visit index page and see all peeps
"""
def test_get_peeps(db_connection, page, test_web_address):
    #seed database with the chitter_db
    db_connection.seed("seeds/chitter_database.sql")

    #we load a virtual browser and navigate to the / page
    page.goto(f"http://{test_web_address}/")

    #we look at all the peeps
    peep_items = page.locator(".t-peep")

    #We assert that it has the peeps in it
    expect(peep_items).to_have_text([
        "This is my first peep. I am happy."
    ])

# === End Example Code ===
