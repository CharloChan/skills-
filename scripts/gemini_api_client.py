#!/usr/bin/env python3
"""
Gemini API 客户端 - 用于茶具图片分析和精修
"""
import os
import sys
import json
import argparse
import base64
from pathlib import Path

try:
    import google.generativeai as genai
except ImportError:
    print("错误: 请先安装 google-generativeai 库")
    print("运行: pip install google-generativeai")
    sys.exit(1)


def load_config():
    """从config.json加载配置"""
    script_dir = Path(__file__).parent.parent
    config_path = script_dir / "config.json"

    if not config_path.exists():
        print(f"错误: 配置文件不存在: {config_path}")
        print("请复制 config.json.example 为 config.json 并填写您的 API Key")
        sys.exit(1)

    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_image(image_path):
    """加载图片文件"""
    if not os.path.exists(image_path):
        print(f"错误: 图片文件不存在: {image_path}")
        sys.exit(1)

    return Path(image_path)


def analyze_image(image_path, prompt_file=None):
    """使用 Gemini 分析图片"""
    config = load_config()
    genai.configure(api_key=config['gemini_api_key'])

    # 加载分析提示词
    if prompt_file and os.path.exists(prompt_file):
        with open(prompt_file, 'r', encoding='utf-8') as f:
            prompt = f.read()
    else:
        prompt = "请详细分析这张茶具图片，包括：器型、材质、瑕疵、建议的精修参数。"

    # 调用 Gemini API
    model = genai.GenerativeModel(config['gemini_analyze_model'])
    image_part = genai.upload_file(image_path)

    response = model.generate_content([prompt, image_part])

    return response.text


def retouch_image(image_path, prompt_file, output_path=None):
    """使用 Gemini 精修图片"""
    config = load_config()
    genai.configure(api_key=config['gemini_api_key'])

    # 加载精修指令
    if not os.path.exists(prompt_file):
        print(f"错误: 精修指令文件不存在: {prompt_file}")
        sys.exit(1)

    with open(prompt_file, 'r', encoding='utf-8') as f:
        prompt = f.read()

    # 调用 Gemini Image API
    model = genai.GenerativeModel(config['gemini_retouch_model'])
    image_part = genai.upload_file(image_path)

    response = model.generate_content([prompt, image_part])

    # 保存精修后的图片
    if output_path is None:
        img_path = Path(image_path)
        output_path = img_path.parent / f"{img_path.stem}_retouched{img_path.suffix}"

    # 这里需要根据实际的 Gemini API 响应格式来保存图片
    # 目前假设响应中包含图片数据
    if hasattr(response, 'image_data'):
        with open(output_path, 'wb') as f:
            f.write(response.image_data)
        print(f"✅ 精修完成，已保存到: {output_path}")
    else:
        print("⚠️ API 响应中未找到图片数据")
        print(f"响应内容: {response.text}")

    return str(output_path)


def main():
    parser = argparse.ArgumentParser(description='Gemini API 客户端 - 茶具图片分析和精修')
    parser.add_argument('action', choices=['analyze', 'retouch'], help='操作类型: analyze(分析) 或 retouch(精修)')
    parser.add_argument('image', help='图片文件路径')
    parser.add_argument('--prompt', help='提示词文件路径')
    parser.add_argument('--output', help='输出文件路径 (仅用于 retouch)')

    args = parser.parse_args()

    if args.action == 'analyze':
        result = analyze_image(args.image, args.prompt)
        print(result)
    elif args.action == 'retouch':
        if not args.prompt:
            print("错误: retouch 操作需要 --prompt 参数")
            sys.exit(1)
        result = retouch_image(args.image, args.prompt, args.output)


if __name__ == '__main__':
    main()
