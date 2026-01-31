from playwright.sync_api import Page, expect

"""
We can list out all the peeps
"""
def test_get_peeps(db_connection, page, test_web_address):
    # We seed our database with the chitter store seed file
    db_connection.seed("seeds/chitter_database.sql")

    # We load a virtual browser and navigate to the / page
    page.goto(f"http://{test_web_address}/")

    # We look at all the <li> tags
    peep_items = page.locator(".t-peep")

    # We assert that it has the books in it
    expect(peep_items).to_contain_text([
        'This is my first peep. I am happy.',
        'Just had my morning coffee ☕ Feeling great!',
        'Working on my new project — excited to share soon!',
        'It’s raining outside, perfect day for coding 🌧️',
        'Weekend getaway to the coast was amazing 🌊',
        'Learning Flask today — pretty fun so far!',
        'Can’t believe how fast this week went by!',
        'Just deployed my first web app 🎉',
        'Reading a great book on Python best practices.',
        'Late-night debugging session… wish me luck 😅'
    ])