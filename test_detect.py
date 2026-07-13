from detect import detect_potholes

detections, output = detect_potholes(
    "images/road-1.jpeg"
)

print()

print("Detection Results")

print("--------------------------")

for d in detections:

    print(d)

print()

print("Annotated Image Saved At:")

print(output)