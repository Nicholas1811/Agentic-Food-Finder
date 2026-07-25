
---

## 1. User Service

#### Table: `users`
| Field Name | Data Type | Key / Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | Primary Key | Unique identifier for the user. |
| `username` | `VARCHAR(50)` | UNIQUE, NOT NULL | User's unique handle/display name. |
| `email` | `VARCHAR(255)` | UNIQUE, NOT NULL | User's email address for notifications and account recovery. |
| `date_joined` | `TIMESTAMP WITH TIME ZONE` | DEFAULT `NOW()` | Exact timestamp when the account was created. |
| `last_logged_in` | `TIMESTAMP WITH TIME ZONE` | NULLABLE | Timestamp of the user's most recent successful login. |

#### Data Types Required
- UserProfileDTO: To get the entire user's information. 
    - username, email, date_joined, last_logged_in
- SignUpDTO: 
    - username, email, password ( not stored )

#### API Endpoints Required
- POST /user 
    - Add a user record to the user table.
    - Returns 201 Created
    - Edge Cases
        - If email is not formatted correctly, return 400 error code, bad request
        - If username is not unique, return custom error (400 underlying)
- GET /user/{id}
    - Get a user's information
    - Returns 200 OK
- PATCH /user/{id}
    - Update user's information
    - Edge Cases
        - If email is not formatted correctly, return 400 error code, bad request
        - If username is not unique, return custom error (400 underlying)
- DELETE /user/{id}
    - Delete user's information
    - Returns 204 Deleted
    - Edge Cases
        - If the person is not found, return 404 error code.

#### Framework used for user service
- It is encouraged to used something typed for code safety, thus, TypeScript will be used for the programming.

#### Database 
- For cheap development, Supabase will be utilised to store the user information in the database. However, bigger databases can be chosen in the future to scale horizontally and vertically as well.

## 2. Location Service
#### Data Types Required
- UserLocation: Lat,Lng

#### API Endpoints needed
- POST /location endpoint
    - Calls the Google Maps API endpoint and returns a list of food places regarding that area and associated information.
    - Should return
    - Edge cases
        - If lat lng is empty, there will be a error 400

#### Framework used for location service
- Since it is just a simple API call, a small server like a FastAPI endpoint would work.

#### Integration Testing and Unit Testing
- Test on successful lat lng, and empty lat lng.


---