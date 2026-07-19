import cv2
import face_recognition
import os
import numpy as np

def load_known_faces(data_folder='data'):
    known_encodings = []
    known_names = []
    
    for filename in os.listdir(data_folder):
        if filename.lower().endswith(('.jpg', '.png', '.jpeg')):
            name = os.path.splitext(filename)[0]
            image_path = os.path.join(data_folder, filename)
            
            # 1. قراءة الصورة بـ OpenCV
            img = cv2.imread(image_path)
            
            if img is not None:
                # 2. تحويل إجباري لـ RGB (OpenCV كيقرا BGR)
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                
                # 3. إجبار الصورة تكون 8-bit (uint8) وهادي هي النقطة اللي كيحماق عليها dlib
                img_final = img_rgb.astype(np.uint8)
                
                # 4. دابا عاد نصيفطوها للمكتبة
                encodings = face_recognition.face_encodings(img_final)
                
                if len(encodings) > 0:
                    known_encodings.append(encodings[0])
                    known_names.append(name)
                    print(f"تم تحميل الوجه: {name}")
                else:
                    print(f"لم يتم العثور على وجه في: {filename}")
    return known_encodings, known_names

def recognize_face(frame, known_encodings, known_names):
    # تصغير الصورة باش تسرع الخدمة
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
    
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
    
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=0.5) # نقصنا tolerance باش يسهال التعرف
        name = "Unknown"
        
        face_distances = face_recognition.face_distance(known_encodings, face_encoding)
        best_match_index = np.argmin(face_distances)
        
        if matches[best_match_index]:
            name = known_names[best_match_index]
            return name # كيرجع السمية
            
    return None