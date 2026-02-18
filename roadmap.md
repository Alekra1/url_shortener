Here is a step-by-step plan to build your URL shortener. This plan focuses on **what** to build, not the code itself.

### Phase 1: Preparation

Before writing logic, organize your workspace.

1. **Folder Structure:** Create a main folder for your project. Inside, create a subfolder (like `app`) for your Python code.
2. **Dependencies:** Create a file to list the libraries you need. You will need:
* `fastapi` (for the web app)
* `uvicorn` (to run the server)
* `sqlalchemy` (to talk to the database)
* `psycopg2` or `asyncpg` (the driver for Postgres)



### Phase 2: Database Design (SQLAlchemy)

You need to define how data is saved.

1. **Define the Model:** Create a class in your code that represents a URL entry.
2. **Fields (Columns):** Your table should have these columns:
* **ID:** A unique number for every entry (Integer, Primary Key).
* **Original URL:** The long link the user wants to shorten (String).
* **Short Key:** The unique code (like `abc12`) that identifies the link (String, Unique).
* **Created At:** A timestamp to know when it was made (DateTime).
* *(Optional)* **Clicks:** A counter to see how many times the link was used (Integer).



### Phase 3: The Logic

Decide how you will turn a long URL into a short key.

1. **Key Generation Strategy:** You have two main choices:
* **Random String:** Generate a random set of 5-6 characters (letters and numbers). You must check the database to ensure this string doesn't already exist.
* **Hashing:** Take the original URL and turn it into a unique string using a math formula.
* *Recommendation:* Start with the **Random String** method. It is easier to write and understand.



### Phase 4: The API (FastAPI)

Now, build the doors that users will use to interact with your app.

1. **Database Session:** Create a system to open a connection to the database at the start of a request and close it when the request is done (often called a "dependency").
2. **Endpoint 1: Create Short URL (POST)**
* **Input:** The user sends the long URL string.
* **Action:**
1. Validate that the URL is real (starts with http/https).
2. Generate a unique "Short Key" using your logic from Phase 3.
3. Save the Long URL and the Short Key to the database using SQLAlchemy.


* **Output:** Return the full short URL to the user (e.g., `http://localhost/abc12`).


3. **Endpoint 2: Redirect (GET)**
* **Input:** The user visits `/{short_key}`.
* **Action:**
1. Search the database for this specific Short Key.
2. If found: Get the "Original URL" associated with it.
3. If not found: Return a "404 Not Found" error.


* **Output:** Use a FastAPI response method to strictly **redirect** the user's browser to the "Original URL".



### Phase 5: Infrastructure (Docker)

This connects your app to the database.

1. **Dockerfile:** Create a file that tells Docker how to build your Python app. It should:
* Use a Python base image.
* Copy your requirements file and install them.
* Copy your app code.
* Set the command to run the app.


2. **Docker Compose:** Create a `docker-compose.yml` file to run two services together:
* **Service 1 (DB):** The PostgreSQL database. Set the username, password, and database name here using environment variables.
* **Service 2 (Web):** Your FastAPI app.
* It must "depend on" the DB service.
* It needs the **same** database password/username details so it can connect.





### Phase 6: Testing Flow

1. Run `docker-compose up` to start everything.
2. Go to the automatic docs (`/docs`).
3. Use the **POST** endpoint to shorten `https://www.google.com`. Copy the key it gives you.
4. Open a new browser tab and type `http://localhost/<your-key>`.
5. Verify that it takes you to Google.

Would you like help writing the **Dockerfile** part first?
