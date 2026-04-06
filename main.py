import os
import shutil
import xml.etree.ElementTree as ET

# Define your class names directly in the code
# class_names = ['Damaged', 'Green', 'Ripe', 'Turning']  # Add your class names here
class_names = ['Healthy', 'Powdery', 'Downy']

# Define the function to convert a single YOLO .txt file to a custom .labelxml
def convert_yolo_to_custom_xml(txt_path, output_xml_path):
    try:
        # Create the root XML element
        annotations = ET.Element('Annotations')

        # Read the YOLO-format .txt file
        with open(txt_path, 'r') as file:
            # For each object listed in the .txt file
            for line in file:
                data = line.strip().split()
                class_index = int(data[0])  # Class ID (e.g., 0, 1, 2, etc.)
                x_center = float(data[1])  # Normalized x_center
                y_center = float(data[2])  # Normalized y_center
                width = float(data[3])     # Normalized width
                height = float(data[4])    # Normalized height

                # Create a new Annotation element
                annotation = ET.SubElement(annotations, 'Annotation')
                obj = ET.SubElement(annotation, 'Object')

                # Name of the object (class name)
                name = ET.SubElement(obj, 'Name')
                name.text = class_names[class_index]  # Get class name by index

                # Bounding box coordinates (normalized)
                bndbox = ET.SubElement(obj, 'Bndbox')

                # Add X, Y, Width, Height tags with normalized values
                x_tag = ET.SubElement(bndbox, 'X')
                x_tag.text = str(x_center)

                y_tag = ET.SubElement(bndbox, 'Y')
                y_tag.text = str(y_center)

                width_tag = ET.SubElement(bndbox, 'Width')
                width_tag.text = str(width)

                height_tag = ET.SubElement(bndbox, 'Height')
                height_tag.text = str(height)

        # Create the XML tree and write to the output file
        tree = ET.ElementTree(annotations)

        # Write the XML tree to the file
        with open(output_xml_path, 'wb') as f:
            tree.write(f, encoding='UTF-8', xml_declaration=True)

        # Add a final newline after writing the XML content
        with open(output_xml_path, 'a', encoding='UTF-8') as f:
            f.write('\n')

        # Debugging: Confirm the .labelxml file was created
        print(f"Successfully created XML: {output_xml_path}")

    except Exception as e:
        print(f"Error processing {txt_path}: {e}")

# Function to process a folder of .txt files and convert them to .labelxml, then move to folders
def convert_folder_of_txts(input_folder, output_folder):
    for filename in os.listdir(input_folder):
        if filename.endswith('.txt'):
            # Create the output XML file path
            xml_filename = os.path.splitext(filename)[0] + '.labelxml'
            xml_filepath = os.path.join(output_folder, xml_filename)

            # Full path of the .txt file
            txt_filepath = os.path.join(input_folder, filename)

            # Convert the .txt to .labelxml
            convert_yolo_to_custom_xml(txt_filepath, xml_filepath)

            # Debugging: Check if the .labelxml file exists before moving
            if os.path.exists(xml_filepath):
                print(f"XML file ready to move: {xml_filepath}")
            else:
                print(f"Error: XML file not found at {xml_filepath}")

            # Create a subfolder with the same name as the .txt file (without extension)
            subfolder_name = os.path.splitext(filename)[0]
            subfolder_path = os.path.join(output_folder, subfolder_name)

            # Create the subfolder if it doesn't exist
            if not os.path.exists(subfolder_path):
                os.makedirs(subfolder_path)

            # Move the .labelxml file to the subfolder
            try:
                shutil.move(xml_filepath, os.path.join(subfolder_path, xml_filename))
                print(f"Moved {xml_filename} to {subfolder_path}")
            except FileNotFoundError as e:
                print(f"Error moving file {xml_filename}: {e}")
                print(f"Source path: {xml_filepath}")
                print(f"Destination path: {os.path.join(subfolder_path, xml_filename)}")

# Example usage:
input_folder = r'C:\Users\HP\Downloads\cucumber_disease_resize_V2\labels'  # Path to your .txt files
output_folder = r'C:\Users\HP\OneDrive\Documents\DeepCraft\Cucumber\Data'  # Path to save the .labelxml files

# Convert all .txt files in the input folder and move to subfolders
convert_folder_of_txts(input_folder, output_folder)