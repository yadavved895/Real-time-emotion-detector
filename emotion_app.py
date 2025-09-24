
# # import cv2
# # import base64
# # import asyncio
# # from fastapi import FastAPI, WebSocket
# # from deepface import DeepFace


# # app = FastAPI()

# # @app.get("/")
# # async def root():
# #     return {"message": "Facial Emotion Recognition Backend Running ✅"}

# # @app.websocket("/ws")
# # async def websocket_endpoint(websocket: WebSocket):
# #     await websocket.accept()

# #     cap = cv2.VideoCapture(0)  # Open webcam

# #     if not cap.isOpened():
# #         # If camera can't be opened, keep socket alive and notify
# #         while True:
# #             await websocket.send_json({"emotion": "Camera not detected ❌", "frame": None})
# #             await asyncio.sleep(1)  # send message every second
# #     else:
# #         try:
# #             while True:
# #                 ret, frame = cap.read()
# #                 if not ret:
# #                     await websocket.send_json({"emotion": "Camera read error ❌", "frame": None})
# #                     await asyncio.sleep(1)
# #                     continue  # don't break, keep alive

# #                 # Convert to RGB (DeepFace expects RGB, OpenCV gives BGR)
# #                 rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

# #                 try:
# #                     # Run emotion detection
# #                     result = DeepFace.analyze(rgb_frame, actions=['emotion'], enforce_detection=False)
# #                     emotion = result[0]['dominant_emotion']
# #                 except Exception:
# #                     emotion = "Error"

# #                 # Encode frame to send as Base64 string
# #                 _, buffer = cv2.imencode('.jpg', frame)
# #                 frame_bytes = base64.b64encode(buffer).decode('utf-8')

# #                 # Send both emotion + image
# #                 await websocket.send_json({
# #                     "emotion": emotion,
# #                     "frame": frame_bytes
# #                 })

# #                 await asyncio.sleep(0.2)  # ~5 FPS
# #         finally:
# #             cap.release()
# #             await websocket.close()

# #=================

# import cv2
# import base64
# import numpy as np
# import asyncio
# import json
# from fastapi import FastAPI, WebSocket
# from deepface import DeepFace

# app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Facial Emotion Recognition Backend Running ✅"}

# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     print("Client connected ✅ - emotion_app.py:79")

#     try:
#         while True:
#             # Receive JSON with base64 frame
#             data = await websocket.receive_text()
#             data = json.loads(data)

#             if "frame" in data:
#                 frame_data = data["frame"]

#                 # Remove header "data:image/jpeg;base64,"
#                 frame_data = frame_data.split(",")[1]
#                 img_bytes = base64.b64decode(frame_data)

#                 # Convert to OpenCV image
#                 np_arr = np.frombuffer(img_bytes, np.uint8)
#                 frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

#                 # Run emotion detection
#                 try:
#                     result = DeepFace.analyze(
#                         frame,
#                         actions=["emotion"],
#                         enforce_detection=False
#                     )

#                     emotion = result[0]["dominant_emotion"]

#                 except Exception as e:
#                     print("DeepFace error: - emotion_app.py:109", e)
#                     emotion = "unknown"

#                 # Send emotion back to frontend
#                 await websocket.send_text(json.dumps({"emotion": emotion}))

#     except Exception as e:
#         print("WebSocket error: - emotion_app.py:116", e)

#     finally:
#         await websocket.close()
#         print("Client disconnected ❌ - emotion_app.py:120")

#==============

# import cv2
# import base64
# import numpy as np
# import asyncio
# import json
# from fastapi import FastAPI, WebSocket
# from deepface import DeepFace

# from fastapi import FastAPI, WebSocket

# app = FastAPI()

# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     while True:
#         await websocket.send_json({"emotion": "happy"})


# app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Facial Emotion Recognition Backend Running ✅"}

# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     print("Client connected ✅ - emotion_app.py:152")

#     try:
#         while True:
#             # Receive JSON with base64 frame
#             data = await websocket.receive_text()
#             data = json.loads(data)

#             if "frame" in data:
#                 frame_data = data["frame"]

#                 # Remove header "data:image/jpeg;base64,"
#                 frame_data = frame_data.split(",")[1]
#                 img_bytes = base64.b64decode(frame_data)

#                 # Convert to OpenCV image
#                 np_arr = np.frombuffer(img_bytes, np.uint8)
#                 frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

#                 # Run emotion detection
#                 try:
#                     result = DeepFace.analyze(
#                         frame,
#                         actions=["emotion"],
#                         enforce_detection=False
#                     )

#                     emotion = result[0]["dominant_emotion"]

#                 except Exception as e:
#                     print("DeepFace error: - emotion_app.py:182", e)
#                     emotion = "unknown"

#                 # Send emotion back to frontend
#                 await websocket.send_text(json.dumps({"emotion": emotion}))

#     except Exception as e:
#         print("WebSocket error: - emotion_app.py:189", e)

#     finally:
#         await websocket.close()
#         print("Client disconnected ❌ - emotion_app.py:193")

#=============

# main.py
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend (React) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (you can restrict later)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Backend running ✅"}

# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Just sending a dummy emotion for now
            await websocket.send_json({"emotion": "happy"})
    except Exception as e:
        print("WebSocket closed: - emotion_app.py:225", e)
