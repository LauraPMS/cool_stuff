import os
from PIL import Image

def generate_animated_ascii_svg(image_path, output_path, width=80):
    ASCII_CHARS = ["@", "%", "#", "*", "+", "=", "-", ":", " ", " ", " "]
    
    try:
        image = Image.open(image_path).convert("L")
    except Exception as e:
        print(f"Erreur lors de l'ouverture de {image_path} : {e}")
        return

    aspect_ratio = image.height / image.width
    new_height = int(width * aspect_ratio * 0.5)
    image = image.resize((width, new_height))
    pixels = image.getdata()
    
    ascii_str = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    lines = [ascii_str[index: index + width] for index in range(0, len(ascii_str), width)]
    
    char_width = 7.7
    line_height = 15
    svg_width = int(width * char_width) + 40
    svg_height = int(new_height * line_height) + 40
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}" font-family="JBMono,ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace">
<style>
    .a{{fill:#6e7681}}
    @media(prefers-color-scheme:dark){{.a{{fill:#c9d1d9}}}}
</style>
'''
    
    for i, line in enumerate(lines):
        line_escaped = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        delay = i * 0.09
        anim_dur = 0.09
        rect_width = width * char_width
        y_text = 25.2 + (i * line_height)
        y_rect = 15 + (i * line_height)
        
        svg += f'''
<clipPath id="c{i}">
    <rect x="14" y="{y_rect-1}" height="{line_height}" width="0">
        <animate attributeName="width" from="0" to="{rect_width:.1f}" begin="{delay:.2f}s" dur="{anim_dur}s" fill="freeze"/>
    </rect>
</clipPath>
<g clip-path="url(#c{i})">
    <text xml:space="preserve" x="14" y="{y_text:.1f}" class="a" font-size="12.9">{line_escaped}</text>
</g>
<rect y="{y_rect}" width="6" height="12" class="a" opacity="0">
    <animate attributeName="x" from="14" to="{14 + rect_width:.1f}" begin="{delay:.2f}s" dur="{anim_dur}s" fill="freeze"/>
    <set attributeName="opacity" to="0.8" begin="{delay:.2f}s"/>
    <set attributeName="opacity" to="0" begin="{delay + anim_dur:.2f}s"/>
</rect>'''
        
    svg += "\n</svg>"
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Succès ! Fichier généré : {output_path}")

def process_directories():
    input_dir = "img"
    output_dir = "result_svg"
    
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)
        print(f"Le dossier '{input_dir}' a été créé. Mets-y tes photos et relance le script.")
        return
        
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    valid_extensions = ('.jpg', '.jpeg', '.png', '.webp')
    images_trouvees = False
    
    for filename in os.listdir(input_dir):
        if filename.lower().endswith(valid_extensions):
            images_trouvees = True
            input_path = os.path.join(input_dir, filename)
            
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_dir, f"{base_name}_anime.svg")
            
            print(f"Traitement de {filename}...")
            generate_animated_ascii_svg(input_path, output_path)
            
    if not images_trouvees:
        print(f"Aucune image trouvée dans le dossier '{input_dir}'.")

if __name__ == "__main__":
    process_directories()