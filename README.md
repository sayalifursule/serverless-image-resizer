# Serverless Image Resizer (AWS)

## About the Project

I built this project while learning AWS to understand how real-world systems handle file processing without using servers.

The idea is simple: whenever an image is uploaded, it automatically gets resized and saved — without any manual work.

---

## Tech Used

* AWS Lambda
* Amazon S3
* Python (Pillow)

---

## How It Works

* I upload an image to an S3 bucket
* That upload triggers a Lambda function
* The function resizes the image to 300x300
* The resized image is saved in another S3 bucket

---

## Screenshots

### Input Bucket

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/176f23f4-0871-4e09-91d3-8ab664ca34d4" />


### Output Bucket

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/eae5a38b-16c1-434f-84c8-e603e3fbc048" />


### Lambda Code

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/396a253e-e79b-47bf-88ee-97131540219a" />


### Trigger Setup

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/c6611b31-3d30-43c1-aefe-08cc9444aac7" />

---

## What This Project Shows

- Built a complete event-driven workflow using AWS services  
- Integrated S3 with Lambda for automated processing  
- Handled real-world debugging scenarios (permissions, triggers, runtime issues)  
- Implemented a scalable serverless solution without managing servers  
---

## What I Learned

Honestly, this project wasn’t just about writing code — most of the learning came from debugging.

* Setting up Lambda layers (Pillow) was tricky
* Faced runtime mismatch issues (Node vs Python)
* Had to fix S3 trigger and permission errors
* Learned how to debug using CloudWatch logs

This gave me a much clearer understanding of how AWS actually works in real scenarios.

---

## Final Thought

This project is part of a series of hands-on cloud and DevOps projects I’ve built to gain practical experience with real-world systems.
Working on multiple projects has helped me understand not just how to build solutions, but also how to debug and improve them effectively.
