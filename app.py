from pymongo import MongoClient
from bson.objectid import ObjectId
from bson.errors import InvalidId
from dotenv import load_dotenv
import os

# Connect to MongoDB

load_dotenv()

try:
    client = MongoClient(os.getenv("MONGO_URI"))
    client.admin.command("ping")
    print("Connected to MongoDB Atlas successfully!\n")
except Exception:
    print("Could not connect to MongoDB")
    exit()

db = client["ytmanager"]
video_collection = db["videos"]

# Functions

def list_all_videos():
    videos = list(video_collection.find())

    if not videos:
        print("\nNo videos found\n")
        return
    
    print("\n")
    for video in videos:
        print(f"ID       : {video['_id']}")
        print(f"Name     : {video['name']}")
        print(f"Duration : {video['time']}")
        print("\n")

def add_video(name, duration):
    result = video_collection.insert_one({
        "name": name,
        "time": duration
    })

    print("Video added successfully!\n")


def update_video(name, duration, index):
    try:
        obj_id = ObjectId(index)
    except InvalidId:
        print("Invalid Object ID\n")
        return
    
    result = video_collection.update_one(
        {"_id": obj_id},
        {"$set": {
            "name": name,
            "time": duration
        }}
    )

    if result.modified_count:
        print("Video updated successfully!\n")
    else:
        print("No video found with that ID or no changes were made\n")


def delete_video(index):
    try:
        obj_id = ObjectId(index)
    except InvalidId:
        print("Invalid Object ID\n")
        return
    
    result = video_collection.delete_one({"_id": obj_id})

    if result.deleted_count:
        print("Video deleted successfully!\n")
    else:
        print("No video found with that ID\n")


# Main Program

def main():

    while True:
        print("YOUTUBE MANAGER")
        print("1. List All Videos")
        print("2. Add Video")
        print("3. Update Video")
        print("4. Delete Video")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice : "))
        except ValueError:
            print("Please enter a valid number\n")
            continue

        match choice:
            case 1:
                list_all_videos()
            case 2:
                name = input("\nEnter video name : ")
                duration = input("Enter video duration : ")
                add_video(name, duration)
            case 3:
                index = input("\nEnter Video ID : ")
                name = input("Enter new video name : ")
                duration = input("Enter new video duration : ")
                update_video(name, duration, index)
            case 4:
                index = input("\nEnter Video ID : ")
                delete_video(index)
            case 5:
                print("Exiting App")
                break
            case _:
                print("Invalid choice. Please try again\n")


if __name__ == "__main__":
    main()