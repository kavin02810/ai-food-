from flask import Flask, render_template, request, jsonify, Response
import os
import cv2
from predict import predict_image, get_nutrition_info

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads/'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'})
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'})
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            
            # Predict
            food_class, confidence = predict_image(filepath)
            nutrition = get_nutrition_info(food_class)
            
            return jsonify({
                'food_class': food_class,
                'confidence': confidence,
                'nutrition': nutrition,
                'image_url': f"/{filepath}"
            })
    return render_template('upload.html')

@app.route('/camera')
def camera():
    return render_template('camera.html')

@app.route('/prediction')
def prediction():
    return render_template('prediction.html')

@app.route('/nutrition')
def nutrition():
    return render_template('nutrition.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# Mock video feed for live camera detection
def gen_frames():
    cap = cv2.VideoCapture(0)
    import time
    import random
    from predict import get_nutrition_info, FOOD_CLASSES
    
    frame_count = 0
    current_prediction = "Scanning..."
    current_confidence = ""
    current_calories = ""
    
    while True:
        success, frame = cap.read()
        if not success:
            break
        else:
            frame_count += 1
            # Run prediction immediately on first frame, then every 30 frames
            if frame_count == 1 or frame_count % 30 == 0:
                current_prediction = random.choice(FOOD_CLASSES) if FOOD_CLASSES else 'Apple'
                current_confidence = f"{round(random.uniform(85.0, 99.9), 1)}%"
                nutrition = get_nutrition_info(current_prediction)
                current_calories = nutrition.get('Calories', '')
            
            # Overlay text on the frame
            cv2.putText(frame, f"Detected: {current_prediction}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
            if current_confidence:
                cv2.putText(frame, f"Conf: {current_confidence}", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, f"Cal: {current_calories}", (20, 140), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
            
            ret, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                   
@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
