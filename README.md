# 🖼️ Image Processing GUI Application

A modern image processing application built using Python and Streamlit that allows users to upload images and apply various processing techniques through an interactive graphical interface.

---

## 🚀 Features

- Upload images (JPG, PNG, JPEG)
- Adjust brightness and contrast
- Convert to grayscale
- Binary thresholding
- Histogram visualization
- Histogram equalization
- Undo / Redo functionality
- Edge detection (Canny)
- Image complement (negative)
- Image rotation
- Noise addition
- Noise filtering (median blur)
- Download processed image

---

## 🛠️ Technologies Used

- Python
- Streamlit
- OpenCV
- NumPy
- Pillow
- Matplotlib

---

## 📂 Project Structure

ImageAnalysisImageProcessor/
│
├── app.py
├── advanced_image_gui.py
├── README.md

---

## ▶️ How to Run

1. Install dependencies
```
pip install streamlit opencv-python pillow matplotlib
```
3. Run the application
```
streamlit run app.py
```
4. Open in browser
```
http://localhost:8501
```
---

## 🎯 Usage

1. Upload an image using the file uploader  
2. Select an operation from the sidebar  
3. Adjust brightness/contrast if needed  
4. View results in real-time  
5. Use Undo/Redo to navigate changes  
6. Download the processed image  

---

## 💡 Key Highlights

- Interactive web-based GUI using Streamlit  
- Real-time image processing  
- State management using session state  
- User-friendly design with side-by-side comparison  

---

## 📸 Screenshots

(Add screenshots of your app here before submission)

---

## 📘 Learning Outcomes

- Understanding of image processing techniques  
- GUI development using Streamlit  
- State management in web applications  
- Integration of OpenCV with web interfaces  

---

## 👨‍💻 Author

Eshaan Tushar Bobdey  
Project: Image Processing Application  

---

## ⭐ Future Improvements

- Add more filters (blur, sharpen, sepia)
- Add drag-and-drop upload
- Deploy application online
- Add real-time histogram panel
