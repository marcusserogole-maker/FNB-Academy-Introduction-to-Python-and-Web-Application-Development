#API URL
https://6b17690a130972d84bdbdf70.mockapi.io/api/collegedropout/songs

import requesta
#get all the songs

print(********************Get all the songs*****************************)

API_URL = "https://6b17690a130972d84bdbdf70.mockapi.io/api/collegedropout/songs"

try:
getallsongs = requests.get(API_URL)
getallsongs.raise_for_status #raise any extension we encounter
apiRespone = getallsongs.json()
print("Status Code:",getallsongs.status.code)
print("Songa We Received : ", apiResponse)
except requests.exceptions.HTTPError as httperror:
    print("HTTP GET ERROR:", httperror)

    #2Creating a new song
addNewSong = {"id": 6

}"