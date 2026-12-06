import os
import shutil

folder = input("Enter folder path: ")

if not os.path.exists(folder):
    print("Folder not found!")

else:
    destination = os.path.join(folder, "JPG_Files")
    os.makedirs(destination, exist_ok=True)

    count = 0

    for file in os.listdir(folder):
        if file.lower().endswith((".jpg", ".jpeg")):
            source = os.path.join(folder, file)
            target = os.path.join(destination, file)

            if os.path.isfile(source):
                shutil.move(source, target)
                count += 1

    print("JPG files moved successfully!")
    print("Total files moved:", count)