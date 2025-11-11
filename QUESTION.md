50-Minute Coding Challenge: Book Inventory API (Flask & PyMongo)
Objective
Design, implement, and test a simple RESTful API for managing a book inventory. This challenge tests your ability to set up a Flask application, manage direct connections to a MongoDB database using pymongo (without an ORM), implement full CRUD operations, and handle basic data validation and HTTP responses.
Target Time: 50 Minutes
Technical Stack & Constraints
Framework: Python 3.x and Flask.
Database: MongoDB (Assume a running local instance or accessible URI).
Driver: pymongo. You must use pymongo directly; do not use libraries like Flask-MongoEngine or MongoKit.
Data Format: JSON for requests and responses.
Environment: You may define the MongoDB URI, database name, and collection name as environment variables or constants within the application.
Data Structure
Your MongoDB documents must adhere to the following schema for a single Book record:
Field
Type
Constraint
Description
title
String
Required, Unique
The full title of the book.
author
String
Required
The author's name.
isbn
String
Required, Unique
The 13-digit standard ISBN (e.g., "978-0321765723").
quantity
Integer
Required, Must be $\ge 0$
The number of copies in stock.

Required API Endpoints (CRUD)
Implement the following four endpoints, ensuring appropriate HTTP status codes (200, 201, 400, 404, 500) are used for success and errors.
1. Create a New Book (POST)
Method: POST
Path: /api/v1/books
Request Body: JSON containing title, author, isbn, and quantity.
Success:
Status: 201 Created
Response: JSON representation of the created book, including its MongoDB _id (converted to a string).
Validation / Error Handling:
Return 400 Bad Request if any required field is missing.
Return 400 Bad Request if the provided isbn or title already exists in the database (uniqueness check).
Return 400 Bad Request if the quantity is negative or not an integer.
2. Retrieve Book(s) (GET)
Method: GET
Path 1 (All Books): /api/v1/books
Success: Status 200 OK. Returns a list of all book objects.
Path 2 (Single Book by ISBN): /api/v1/books/<isbn>
Success: Status 200 OK. Returns the JSON object for the matching book.
Error: Return 404 Not Found if no book matches the provided <isbn>.
3. Update an Existing Book (PUT/PATCH)
Method: PUT (You only need to support a full replacement/update for this challenge.)
Path: /api/v1/books/<isbn>
Request Body: JSON containing fields to update (title, author, quantity). The isbn cannot be changed.
Success:
Status: 200 OK
Response: JSON representation of the updated book.
Error Handling:
Return 404 Not Found if the book with the given <isbn> does not exist.
Return 400 Bad Request if the quantity is invalid.
4. Delete a Book (DELETE)
Method: DELETE
Path: /api/v1/books/<isbn>
Success:
Status: 204 No Content
Response: Empty body.
Error Handling:
Return 404 Not Found if the book with the given <isbn> does not exist.

Submission Steps
Write your code in your code editor. E.g. VS Code. Do not use any AI tools or you will be disqualified. Keep your screenshare turned on and look straight into the camera. Finish the assignment within the time limit.
Once you are done, login to Github.com
Create a new public repo called Skynetic-Python-Assignment under your account. 
Publish your code onto this repo in the main branch
Email the repo link to pm@skyneticventures.com and also share it with the test supervisor in the meeting chat
