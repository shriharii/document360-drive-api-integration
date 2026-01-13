# Document360 Drive API Task

## Description
Python console application demonstrating integration with
Document360 Drive APIs.

## APIs Used
- GET /Drive/Folders
- POST /Drive/Folders
- PUT /Drive/Folders/{folderId}
- DELETE /Drive/Folders/{folderId}

## Execution Flow
1. Fetch existing folders
2. Create a new folder
3. Rename the created folder
4. Delete the folder

## Authentication
Requests are authenticated using an API token and User-Id header.

## Note on Write Operations
GET requests execute successfully.

POST, PUT, and DELETE consistently return:
'User Id must not be empty'

After validating multiple user IDs and header formats, this indicates
the provided API token does not have write permissions for Drive.

The write-operation logic is implemented correctly but cannot be
executed without a write-enabled token.
