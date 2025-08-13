import cv2
import tensorflow as tf
import numpy as np
from concurrent.futures import ThreadPoolExecutor
import smtplib
from email.mime.text import MIMEText


model = tf.keras.models.load_model('image_classification_model.h5')  

labels = ['fight','gun','knife']  

def send_email(detected_object):
    sender_email = "mukundacb.dev@gmail.com"  
    receiver_email = "mukundakkwp@gmail.com" 
    password = "kmsh sihf wmfj geec" 

    subject = f"Alert: {detected_object} detected!"
    body = f"Warning! A {detected_object} was detected by the camera system."
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
        print(f"Email alert sent: {detected_object} detected!") 
    except Exception as e:
        print(f"Failed to send email: {e}")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

detection_status = "Normal"
alert_triggered = False

executor = ThreadPoolExecutor(max_workers=1)

while True:
    ret, frame = camera.read()
    if not ret:
        print("Error: Failed to capture image.")
        break

    img = cv2.resize(frame, (128, 128))  
    img = img / 255.0  
    img = np.expand_dims(img, axis=0)  

    predictions = model.predict(img)
    class_idx = np.argmax(predictions)
    class_label = labels[class_idx]
    confidence = np.max(predictions)

    
    if class_label in ["fight","gun","knife"] and confidence > 0.9: 
        detection_status = f"{class_label.capitalize()} detected"
    
        if not alert_triggered:
            executor.submit(send_email, class_label.capitalize())  
            alert_triggered = True  
            print(f"TESTING: {class_label.capitalize()} Detected")  
    else:
        detection_status = "Normal"
        alert_triggered = False  

   
    text = f"Status: {detection_status}"
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.imshow("Camera - Real-time Classification", frame)

   
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


camera.release()
cv2.destroyAllWindows()

executor.shutdown()
