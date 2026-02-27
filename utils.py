import os
import glob
from werkzeug.utils import secure_filename
from PIL import Image, PngImagePlugin
import piexif
from piexif import helper
from zipfile import ZipFile
import google.generativeai as genai

def generate_product_data(api_key, image_path, base_name, keywords):
    genai.configure(api_key=api_key)
    prompt = f"""You are an expert Etsy SEO Optimizer. Write an optimized Title, Tags, and Description for this product.
Base name: {base_name}
User Keywords: {', '.join(keywords)}

IMPORTANT: You MUST return the exact response in this format:
titlte : 
[Your Title Here]
tags :
[Your Tags Here (comma separated)]
description:
[Your Description Here]
"""
    try:
        img = Image.open(image_path)
        # We will try the user's requested model first, then gracefully fall back to known working models
        models_to_try = [
            'gemini-3.1-pro', 
            'gemini-1.5-pro-latest', 
            'gemini-1.5-pro', 
            'gemini-1.5-flash',
            'gemini-pro-vision'
        ]
        
        last_error = None
        for model_name in models_to_try:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content([prompt, img])
                if response and response.text:
                    return response.text
            except Exception as e:
                last_error = e
                continue
                
        return f"titlte :\nError generating title\ntags :\nError generating tags\ndescription:\nError from AI: None of the models worked. Last error: {str(last_error)}"
    except Exception as e:
        return f"titlte :\nError generating title\ntags :\nError generating tags\ndescription:\nError reading image: {str(e)}"

def optimize_images(upload_folder, processed_folder, base_name, keywords, api_key=None):
    """
    Renames images in the upload folder and injects keywords into their EXIF/PNG data.
    Saves the processed images to the processed folder.
    Returns a list of messages about the processing.
    """
    messages = []
    
    # Get all images
    image_files = []
    for ext in ("*.png", "*.jpeg", "*.jpg"):
        image_files.extend(glob.glob(os.path.join(upload_folder, ext)))
    image_files.sort()

    if not image_files:
        return ["No images found to process."]

    keywords_str = ", ".join(keywords)
    
    # Create new folder: product-{base_name}
    product_folder = os.path.join(processed_folder, f"product-{base_name}")
    os.makedirs(product_folder, exist_ok=True)

    for i, old_path in enumerate(image_files, 1):
        ext = os.path.splitext(old_path)[1].lower()
        new_filename = f"{base_name}{ext}" if i == 1 else f"{base_name}-{i}{ext}"
        new_path = os.path.join(product_folder, new_filename)
        
        try:
            # 1. Image Renaming & Saving to Processed Folder
            img = Image.open(old_path)
            
            # 2. Metadata Injection
            if ext in [".jpg", ".jpeg"]:
                try:
                    exif_dict = piexif.load(img.info.get('exif', b''))
                except Exception:
                    exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "Interop": {}, "1st": {}, "thumbnail": None}

                user_comment = helper.UserComment.dump(keywords_str)
                exif_dict["Exif"][piexif.ExifIFD.UserComment] = user_comment
                exif_dict["0th"][piexif.ImageIFD.ImageDescription] = keywords_str.encode("utf-8")
                try:
                    exif_dict["0th"][piexif.ImageIFD.XPKeywords] = keywords_str.encode("utf-16le")
                except Exception:
                    # Filter out non-ascii characters if necessary for XPKeywords
                    safe_keywords = ", ".join([k for k in keywords if all(ord(c) < 128 for c in k)])
                    exif_dict["0th"][piexif.ImageIFD.XPKeywords] = safe_keywords.encode("utf-16le")

                exif_bytes = piexif.dump(exif_dict)
                img.save(new_path, "jpeg", exif=exif_bytes, quality=95)
                messages.append(f"Processed JPEG: {os.path.basename(old_path)} -> {new_filename}")

            elif ext == ".png":
                png_info = PngImagePlugin.PngInfo()
                for k, v in img.info.items():
                    if isinstance(v, str):
                        png_info.add_text(k, v)
                png_info.add_text("Keywords", keywords_str)
                img.save(new_path, "png", pnginfo=png_info)
                messages.append(f"Processed PNG: {os.path.basename(old_path)} -> {new_filename}")

            img.close()
        except Exception as e:
            messages.append(f"Error processing {os.path.basename(old_path)}: {e}")

    # After processing all images, generate the AI description
    if api_key:
        try:
            first_image = image_files[0]
            ai_text = generate_product_data(api_key, first_image, base_name, keywords)
            data_file_path = os.path.join(product_folder, "data.txt")
            with open(data_file_path, "w", encoding="utf-8") as f:
                f.write(ai_text)
            messages.append("Successfully generated AI Title, Tags, and Description in data.txt")
        except Exception as e:
            messages.append(f"AI Generation failed: {e}")

    return messages

def create_zip_archive(source_dir, zip_filename):
    """
    Zips the contents of source_dir into zip_filename.
    """
    with ZipFile(zip_filename, 'w') as zipf:
        for root, _, files in os.walk(source_dir):
            for file in files:
                file_path = os.path.join(root, file)
                # Keep paths inside the zip relative to source_dir
                zipf.write(file_path, os.path.relpath(file_path, source_dir))

def clear_directory(folder_path):
    """Deletes all files within a specific folder to keep things clean."""
    if os.path.exists(folder_path):
        for f in os.listdir(folder_path):
            file_path = os.path.join(folder_path, f)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
            except Exception as e:
                print(f"Error clearing {file_path}: {e}")
