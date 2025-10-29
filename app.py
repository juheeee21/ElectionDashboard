import sqlite3
from flask import Flask, jsonify, request
from flask_cors import CORS

# Create the Flask application
app = Flask(__name__)
CORS(app)

# --- Helper Function ---
# This function will help us convert database rows (tuples)
# into a list of dictionaries. This is a much better
# format for sending as JSON.
def get_db_connection():
    conn = sqlite3.connect('elections.db')
    conn.row_factory = sqlite3.Row # This makes the data come back as dictionaries
    return conn

# --- Our First API Endpoint ---
@app.route('/api/all_data') # This is the URL for our API
def get_all_data():
    # 1. Connect to the database
    conn = get_db_connection()
    
    # 2. Query the data
    query = "SELECT * FROM election_data"
    all_rows = conn.execute(query).fetchall()
    
    # 3. Close the connection
    conn.close()
    
    # 4. Convert rows to a list of dictionaries and return as JSON
    # We use a list comprehension here to make it clean
    return jsonify([dict(row) for row in all_rows])

# --- Run the App ---
@app.route('/api/data') # This is our new filtered endpoint
def get_filtered_data():
    # Start building the base query
    query = "SELECT * FROM election_data WHERE 1=1"
    params = [] # We'll store our filter values here

    # Get filters from the URL (e.g., ?year=2019)
    year = request.args.get('year')
    state = request.args.get('state')
    party = request.args.get('party')
    sex = request.args.get('sex')
    constituency = request.args.get('constituency')

    position = request.args.get('position')

    # ...

    if constituency:
        query += " AND Constituency_Name = ?"
        params.append(constituency)
   
    if position:
        query += " AND Position = ?"
        params.append(position)

    # Add filters to the query if they exist
    if year:
        query += " AND Year = ?"
        params.append(year)
    if state:
        query += " AND State_Name = ?"
        params.append(state)
    if party:
        query += " AND Party = ?"
        params.append(party)
    if sex:
        query += " AND Sex = ?"
        params.append(sex)
    if constituency:
        query += " AND Constituency_Name = ?"
        params.append(constituency)

    # Connect to the database
    conn = get_db_connection()
    # Execute the query with the safe parameters
    rows = conn.execute(query, params).fetchall()
    conn.close()

    # Return the filtered data
    return jsonify([dict(row) for row in rows])

# This part only runs when you execute the script directly
if __name__ == '__main__':
    app.run(debug=True) # debug=True means it will auto-reload when you save