import cv2
import pickle
import cvzone
import numpy as np
import time
import pymongo
# Video feed
cap = cv2.VideoCapture('carPark.mp4')
# client = pymongo.MongoClient("mongodb+srv://himanshuu673:car%40Himanshu@carparkingcluster.eql1if8.mongodb.net") 
# print(client.list_database_names())

with open('CarParkPos', 'rb') as f:
    posList = pickle.load(f)

width, height = 107, 48

# def addDataToDB(free_slots , all_slots):
#     db = client["CarParking"] 
#     collection = db["slots"]  
#     filter = {"slotno": "7"}
#     update = {"$set": {"Time": "5"}}
#     update = {"$set": {"slot": free_slots}}
    
#     result = collection.update_many(filter, update)
#     print(result)

    # # Replace these with your MongoDB connection details
    # mongo_uri = "mongodb://your_username:your_password@your_host:your_port/CarParkingCluster"
    # client = pymongo.MongoClient(mongo_uri)
    # db = client.CarParkingCluster

    # # Access the 'places' collection within the 'CarParkingCluster' schema
    # places_collection = db.places

    # # Specify the name of the place you want to update
    # place_name = "NIT"  # Replace with the actual place name

    # # Find the document by the "name" property
    # place_document = places_collection.find_one({"name": place_name})

    # if place_document:
    #     # Access the 'slots' array within the found document
    #     slots_array = place_document.get("slots", [])
    #     new_time_value = 1
    #     new_in_time_value = 23424
    #     for slot in slots_array:
    #         # Update the "Time" and "InTime" values as needed
    #         slot["Time"] = new_time_value
    #         slot["InTime"] = new_in_time_value

    #     # Update the document with the modified 'slots' array
    #     places_collection.update_one({"_id": place_document["_id"]}, {"$set": {"slots": slots_array}})
    # else:
    #     print(f"Place with name '{place_name}' not found.")

def checkParkingSpace(imgPro ,array):
    spaceCounter = 0

    for pos in posList:
        x, y = pos

        imgCrop = imgPro[y:y + height, x:x + width]
    
        count = cv2.countNonZero(imgCrop)
        
       

        if count < 900:
            color = (0, 255, 0)
            thickness = 5
            spaceCounter += 1
            if posList.index(pos):
                array.append(posList.index(pos))    
            
        else:
            color = (0, 0, 255)
            thickness = 2
  
        cv2.rectangle(img, pos, (pos[0] + width, pos[1] + height), color, thickness)
        cvzone.putTextRect(img, str(posList.index(pos)), (x, y + height - 3), scale=2,
                           thickness=2, offset=0, colorR=color)
        
        

    cvzone.putTextRect(img, f'Free: {spaceCounter}/{len(posList)-1}', (100, 50), scale=3,
                           thickness=5, offset=20, colorR=(0,200,0))
    
    cv2.imshow("Image", img)
    

    # addDataToDB(array,len(posList))
    print("Free Slots")
    print(array)
    print("\nTotal Number of slots")
    print(len(posList))
    # time.sleep(1)
    # print(array)
while True:

    if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    success, img = cap.read()
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)
    imgThreshold = cv2.adaptiveThreshold(imgBlur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                         cv2.THRESH_BINARY_INV, 25, 16)
    imgMedian = cv2.medianBlur(imgThreshold, 5)
    kernel = np.ones((3, 3), np.uint8)
    imgDilate = cv2.dilate(imgMedian, kernel, iterations=1)
    array=[]
    checkParkingSpace(imgDilate,array)
    # print(array)
    cv2.imshow("Image", img)

    # cv2.imshow("ImageBlur", imgBlur)
    # cv2.imshow("ImageThres", imgMedian)
    cv2.waitKey(10)

