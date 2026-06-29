import fitz  # PyMuPDF
import os

pdf_path = "Documento A4 Catálogo tienda de ropa minimalista gris y blanco.pdf"
output_dir = "img/spa/resultados"

os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)

image_count = 0
for page_index in range(len(doc)):
    page = doc[page_index]
    image_list = page.get_images(full=True)
    
    for image_index, img in enumerate(image_list, start=1):
        xref = img[0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        
        # Only save images larger than 50KB to filter out small icons/logos
        if len(image_bytes) > 50000:
            image_filename = f"img_p{page_index + 1}_{image_index}.{image_ext}"
            image_filepath = os.path.join(output_dir, image_filename)
            
            with open(image_filepath, "wb") as f:
                f.write(image_bytes)
            
            print(f"Saved {image_filepath} ({len(image_bytes)} bytes)")
            image_count += 1

print(f"Extraction complete. {image_count} images saved.")
