import json
import os
from tqdm import tqdm

def convert_to_jsonl(input_files, output_file):
    base_image_path = "/liymai24/lz/ABOData/images/original/"
    
    with open(output_file, 'w', encoding='utf-8') as jsonl_out:
        for file in tqdm(input_files):
            with open(file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                for item in data:
                    # # 处理instruction：删除"文案"二字
                    # instruction = item["prompt"]
                    # for img_path in item["images"]:
                    #     record = {
                    #         "task_type": "t2i",
                    #         "instruction": instruction,
                    #         "output_image": os.path.join(base_image_path, img_path)
                    #     }
                    #     jsonl_out.write(json.dumps(record, ensure_ascii=False) + '\n')
                    #     break
                    instruction = item["prompt"]
                    if item["images"]:  # 检查列表是否非空
                        last_img_path = item["images"][-1]  # 使用负索引[-1]
                        record = {
                            "task_type": "t2i",
                            "instruction": instruction,
                            "output_image": os.path.join(base_image_path, last_img_path)
                        }
                        jsonl_out.write(json.dumps(record, ensure_ascii=False) + '\n')

# 使用示例
if __name__ == "__main__":
    input_files = ["/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_0.json"]  # 替换为实际JSON文件路径列表
    for i in range(1,10):
        nxt = "/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_"
        nxt += str(i)
        nxt += ".json"
        input_files.append(nxt)
    others = ["/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_a.json","/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_b.json","/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_c.json","/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_d.json","/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_e.json","/liymai24/lz/ABOData/listings/xiaohongshu_ads_listings_f.json"]
    for s in others:
        input_files.append(s)
    print(input_files)
    input()
    output_file = "/liymai24/lz/ABOData/json2jsonl/t2i.jsonl"
    convert_to_jsonl(input_files, output_file)
    print("Converted")