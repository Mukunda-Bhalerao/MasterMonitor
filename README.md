
# MasterMonitor: Real-Time Threat Detection System

## Description

MasterMonitor is a real-time security monitoring application that utilizes a computer's webcam to detect potential threats. It employs a deep learning model, built with TensorFlow and Keras, to classify video frames and identify specific objects or situations, including fights, guns, and knives. Upon detecting a threat with a high degree of confidence, the system automatically dispatches an email alert to a pre-configured address.

This project consists of two main components: a training script (`MasterMonitor.py`) to build the classification model and an execution script (`camera.py`) that performs the real-time detection and alerting.

## Features

* **Real-Time Video Analysis:** Captures and processes video feed directly from a webcam.
* **Deep Learning-Based Detection:** Uses a pre-trained MobileNetV2 model fine-tuned to recognize specific classes: "fight", "gun", and "knife".
* **Automated Email Alerts:** When a threat is detected with over 90% confidence, an email notification is sent immediately.
* **Asynchronous Notifications:** Email alerts are sent in a separate thread to prevent interruption of the video monitoring feed.
* **Modular Design:** Separate scripts for model training and for running the live camera feed.

## How It Works

1.  **Model Training (`MasterMonitor.py`):**
    * This script uses the MobileNetV2 architecture, pre-trained on the ImageNet dataset, as a base.
    * The top classification layer of the model is removed and replaced with new layers suitable for our specific classes (fight, gun, knife).
    * The script sets up an `ImageDataGenerator` to load and augment training images from a local `data/train` directory, improving the model's ability to generalize.
    * After compiling the model, it is trained on the provided image data. The final trained model is saved as `image_classification_model.h5`.

2.  **Real-Time Detection (`camera.py`):**
    * This is the main execution script. It loads the pre-trained `image_classification_model.h5` file.
    * It accesses the system's primary webcam using OpenCV (`cv2`).
    * In a continuous loop, it reads frames from the webcam, resizes them to 128x128 pixels, and normalizes the pixel values.
    * Each frame is passed to the loaded model, which returns a prediction score for each class.
    * If the confidence score for "fight", "gun", or "knife" exceeds 90%, it triggers an email alert and updates the on-screen status.
    * To avoid spamming, the email alert is only sent once per continuous detection event. The system resets once the threat is no longer detected.

## Setup and Installation

### Prerequisites

* Python 3.x
* A webcam connected to your computer.

### Dependencies

Install the necessary Python libraries using pip:

```bash
pip install tensorflow opencv-python numpy
````

### Configuration

1.  **Clone or download the repository:** Place all files (`camera.py`, `MasterMonitor.py`, `image_classification_model.h5`) in the same directory.
2.  **Configure Email Alerts:** Open the `camera.py` script and modify the following variables inside the `send_email` function with your own credentials:
      * `sender_email`: The email address that will send the alert.
      * `receiver_email`: The email address that will receive the alert.
      * `password`: The app-specific password for the sender's email account. (Note: For Gmail, you'll need to generate an "App Password" from your Google account security settings).

## Usage

To run the monitoring system, execute the `camera.py` script from your terminal:

```bash
python camera.py
```

A window will open showing your webcam feed. The system will print status updates to the console, including any detected threats and confirmation of sent email alerts. To stop the program, close the webcam window or press `Ctrl+C` in the terminal.

## Training a Custom Model (Optional)

If you wish to retrain the model with your own images:

1.  Create the following directory structure:
    ```
    /
    |-- data/
    |   |-- train/
    |   |   |-- fight/
    |   |   |-- gun/
    |   |   |-- knife/
    |   |-- test/
    |   |   |-- fight/
    |   |   |-- gun/
    |   |   |-- knife/
    |-- camera.py
    |-- MasterMonitor.py
    ```
2.  Populate the `train` and `test` subdirectories with corresponding images for each class.
3.  Run the training script:
    ```bash
    python MasterMonitor.py
    ```
4.  This will overwrite the existing `image_classification_model.h5` with your newly trained model.

## Project Files

  * **`MasterMonitor.py`**: The Python script for defining and training the image classification model.
  * **`camera.py`**: The main script that runs the camera feed, performs real-time detection, and sends email alerts.
  * **`image_classification_model.h5`**: The saved and trained Keras model file used for classification.

