import sys
import cv2
import face_logic
import database
import time
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QImage, QPixmap

class AttendanceApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("نظام تسجيل الحضور")
        self.setGeometry(100, 100, 800, 600)
        
        database.init_db()
        self.known_encodings, self.known_names = face_logic.load_known_faces()
        
        self.last_recorded_name = None
        self.last_recorded_time = 0 
        
        self.label = QLabel("جاري التشغيل...")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
        
        # استخدام CAP_DSHOW لحل مشكل الكاميرا في ويندوز
        self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            name = face_logic.recognize_face(frame, self.known_encodings, self.known_names)
            
            current_time = time.time()
            if name and (name != self.last_recorded_name or (current_time - self.last_recorded_time) > 30):
                database.record_attendance(name)
                self.last_recorded_name = name
                self.last_recorded_time = current_time
            
            rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_image.shape
            qt_image = QImage(rgb_image.data, w, h, ch * w, QImage.Format.Format_RGB888)
            self.label.setPixmap(QPixmap.fromImage(qt_image))

    def closeEvent(self, event):
        self.cap.release()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AttendanceApp()
    window.show()
    print("البرنامج بدأ بنجاح!")
    sys.exit(app.exec())