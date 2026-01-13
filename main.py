from api_client import get_all_folders, create_folder, rename_folder

print("Starting program...")

get_all_folders()

create_response = create_folder("My_First_API_Folder")

if create_response.status_code in (200, 201):
    folder_id = create_response.json()["data"]["id"]
    print("Created Folder ID:", folder_id)
else:
    print("Folder creation failed. Exiting.")
    exit()

print("Created Folder ID:", folder_id)

rename_folder(folder_id, "My_First_API_Folder_Renamed")

print("Program finished.")
