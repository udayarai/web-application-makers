import os
from flask import Flask, request, render_template
from lib.database_connection import get_flask_database_connection
from lib.peep_repository import PeepRepository
from lib.user_repository import UserRepository

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==


# == Example Code Below ==

# GET /emoji
# Returns a smiley face in HTML
# Try it:
#   ; open http://localhost:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    # We use `render_template` to send the user the file `emoji.html`
    # But first, it gets processed to look for placeholders like {{ emoji }}
    # These placeholders are replaced with the values we pass in as arguments
    return render_template('emoji.html', emoji=':)')


#This is the home page
@app.route('/', methods=['GET'])
def get_peeps():
    connection = get_flask_database_connection(app)
    peep_repository = PeepRepository(connection)
    peeps = peep_repository.all()

    user_repository = UserRepository(connection)
    users = user_repository.all()

    #this avoids join and keeps single responsibility design of repository pattern
    users_by_id = {} #users_by_id is the lookup dictionary
    for user in users:
        users_by_id[user.user_id] = user #e.g. {1: User(1, email, password, name, username)}
    
    for peep in peeps:
        #peep.user assigns a new attribute
        #.get(peep.user_id) gets the dict value which is the user object value from the dictionary
        peep.user = users_by_id.get(peep.user_id)

    return render_template('chitter/peeps/index.html', peeps=peeps)




# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)

# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
