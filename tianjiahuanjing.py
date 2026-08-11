import re

# 定义映射：文本开头 -> LaTeX 环境
env_map = {
    r'^(?:Theorem)\s+\d+(?:\.\d+)*(?:\.)?\s*': "theorem",
    r'^(?:Proposition)\s+\d+(?:\.\d+)*(?:\.)?\s*': "proposition",
    r'^(?:Corollary)\s+\d+(?:\.\d+)*(?:\.)?\s*': "corollary",
    r'^(?:Lemma)\s+\d+(?:\.\d+)*(?:\.)?\s*': "lemma",
    r'^(?:Definition)\s+\d+(?:\.\d+)*(?:\.)?\s*': "definition",
    r'^(?:Proof)(?:\.)?\s*': "proof",  # Proof / Proof.
}

def process_paragraph(paragraph: str) -> str:
    """
    检测段落开头并包裹相应的 LaTeX 环境
    """
    for pattern, env in env_map.items():
        if re.match(pattern, paragraph, re.IGNORECASE):
            # 删除匹配的整个开头（含编号/句点）
            content = re.sub(pattern, '', paragraph, count=1, flags=re.IGNORECASE).strip()
            return f"\\begin{{{env}}}\n{content}\n\\end{{{env}}}\n"
    return paragraph



def process_latex_file(input_file: str, output_file: str):
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    # 以空行作为段落分割
    paragraphs = re.split(r'\n\s*\n', text)

    processed = [process_paragraph(p) for p in paragraphs]

    new_text = "\n\n".join(processed)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(new_text)


if __name__ == "__main__":
    process_latex_file("graph_theory.tex", "output.tex")
    print("✅ 转换完成，结果已保存到 output.tex")
