"""Entry for make.fun bounty: The Product Photo Prompt Formula."""
import os
LINE = 'Template: "Studio product photo of [product] on [matte surface], [soft window light from left], [45° angle], [85mm lens look], clean [pastel] background, gentle shadow, sharp label text, no hands, no props, e-commerce hero shot." Example: matte ceramic mug on pale oak, soft window light, 45°, 85mm, warm cream background, gentle shadow, sharp logo, no hands.'
def main():
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(LINE+"\n")
    print(LINE)
if __name__=="__main__": main()
