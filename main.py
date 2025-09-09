from PIL import Image

def pixel_art(input_path, output_path, grid_size):
    # Abrir imagen original
    img = Image.open(input_path)
    # Calcular nueva resolución manteniendo proporción
    width, height = img.size
    aspect_ratio = width / height
    if width > height:
        new_width = grid_size
        new_height = int(grid_size / aspect_ratio)
    else:
        new_height = grid_size
        new_width = int(grid_size * aspect_ratio)
    # Redimensionar a tamaño de cuadrícula
    img_small = img.resize((new_width, new_height), resample=Image.BILINEAR)
    # Volver a escalar al tamaño original con efecto pixelado
    result = img_small.resize((width, height), Image.NEAREST)
    return result

def pixel_art_quantized(input_path, output_path, grid_size, num_colors=16):
    """
    Genera pixel art con reducción de colores (cuantización).
    num_colors: número máximo de colores (por ejemplo, 16, 32, 64, 256)
    """
    import os
    if not (1 <= num_colors <= 256):
        raise ValueError(f"num_colors debe estar entre 1 y 256. Valor recibido: {num_colors}")
    result = pixel_art(input_path, None, grid_size)
    # Cuantizar la imagen a la cantidad de colores deseada
    quantized = result.convert("P", palette=Image.ADAPTIVE, colors=num_colors)
    # Forzar extensión .png si la salida es .jpg/.jpeg
    ext = os.path.splitext(output_path)[1].lower()
    if ext in [".jpg", ".jpeg"]:
        output_path = os.path.splitext(output_path)[0] + ".png"
        print("Advertencia: El modo 'P' no es compatible con JPEG. Guardando como PNG:", output_path)
    quantized.save(output_path)
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Genera pixel art a partir de una imagen JPG/PNG.")
    parser.add_argument("input_path", help="Ruta de la imagen de entrada (JPG/PNG)")
    parser.add_argument("output_path", help="Ruta de la imagen de salida (PNG recomendado)")
    parser.add_argument("--grid_size", type=int, default=64, help="Tamaño de la cuadrícula (default: 64)")
    parser.add_argument("--num_colors", type=int, default=256, help="Número máximo de colores (default: 256)")
    args = parser.parse_args()

    pixel_art_quantized(
        args.input_path,
        args.output_path,
        grid_size=args.grid_size,
        num_colors=args.num_colors
    )