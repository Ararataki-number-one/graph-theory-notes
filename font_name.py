from fontTools.ttLib import TTFont

def get_font_names(font_path):
    font = TTFont(font_path)
    names = {}
    for record in font['name'].names:
        name = record.toStr()
        names[record.nameID] = name
    return names

if __name__ == "__main__":
    font_path = r"C:\Users\ZQY\AppData\Local\Microsoft\Windows\Fonts\方正小标宋简体.ttf"  # 改成你的字体路径
    names = get_font_names(font_path)

    print("==== 字体信息 ====")
    print("Full Name (完整名):", names.get(4))
    print("Family (家族名):", names.get(1))
    print("Subfamily (子类):", names.get(2))
    print("PostScript Name (注册名):", names.get(6))  # LaTeX 常用
