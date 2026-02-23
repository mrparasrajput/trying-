
# -------------------- Face Recognition --------------------
def face_recognition_process():
    print("\n--- Face Recognition ---")

    reference_image = cv2.imread("reference.jpg")
    if reference_image is None:
        print("Error: reference.jpg not found!")
        return

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Camera not accessible.")
        return

    face_match = False
    counter = 0

    def check_face(frame):
        nonlocal face_match
        try:
            result = DeepFace.verify(frame, reference_image.copy())
            face_match = result["verified"]
        except Exception:
            face_match = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if counter % 30 == 0:
            threading.Thread(target=check_face, args=(frame.copy(),)).start()
        counter += 1

        msg = "MATCH!" if face_match else "NO MATCH!"
        color = (0, 255, 0) if face_match else (0, 0, 255)

        cv2.putText(frame, msg, (20, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, color, 3)
        cv2.imshow("Face Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
