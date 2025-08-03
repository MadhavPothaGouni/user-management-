This project was initially a single Python file that handled all user management operations in a basic way using Flask and SQLite. While the application was functional, it had many problems that would make it hard to maintain or extend in the future. It also had serious security issues. The goal of this refactor was to improve code quality, fix security risks, and make the project easier to manage.

Here is a detailed breakdown of the changes made:

1. Code Reorganized into Modular Structure

Originally, all logic (routes, database access, validation) was in a single file. Now, the code is split into separate files:

routes.py contains all the API routes (endpoints).

db.py handles database connections and queries.

auth.py manages password hashing and login logic.

utils.py has helper functions like email and password validation.

app.py is now a clean entry point that just starts the app.
This makes it much easier to locate, debug, and update specific parts of the code.

2. Switched to Parameterized SQL Queries

The original code used direct string formatting in SQL statements, which is dangerous and can lead to SQL injection attacks. This has been replaced with parameterized queries throughout the code to ensure user input is safely handled.

3. Secure Password Handling

Previously, passwords were stored in plain text, which is a serious security flaw. Now, passwords are hashed using the hashlib library before being saved. During login, the input password is hashed again and compared with the stored hash.

4. Improved Input Validation

Data sent by the user is now validated before being processed. For example:

All required fields are checked before inserting a user.

Emails are checked to make sure they follow a valid format.

Empty or invalid inputs are handled gracefully.
This reduces the chance of errors or corrupted data in the database.

5. Better Response Formatting

Instead of returning plain strings or raw Python data types, all responses now follow a standard JSON format. This makes it easier for frontend or API clients to consume the output consistently.

6. Removed Redundant Code and Print Statements

Several unnecessary print statements and repeated code blocks were removed. The logic was cleaned up so that each function does only what it needs to do.

7. Added Comments and Improved Readability

Each part of the code is now commented where needed, so it’s easier to understand for future developers. Variable names were improved, and logic was simplified where possible.

8. Project Folder Structure Standardized

The new structure of the project is clear and scalable:

All logic is inside an app/ folder.

The database and its initializer (init_db.py) are kept clean and separate.

Dependencies are listed in requirements.txt.

The changes are documented in this file.

9. Kept All Functional Endpoints the Same

No new features were added. The API still supports:

Checking if the server is up (GET /)

Listing users (GET /users)

Viewing a specific user (GET /user/<id>)

Creating a user (POST /users)

Updating a user (PUT /user/<id>)

Deleting a user (DELETE /user/<id>)

Searching users by name (GET /search)

Logging in (POST /login)

The difference is that now the code behind all these endpoints is safer, cleaner, and easier to maintain.