# !/bin/bash
SHELL_FOLDER=$(cd "$(dirname "$0")";pwd)
cd $SHELL_FOLDER

model_path="/liymai24/hf_cache/hub/models--OmniGen2--OmniGen2/snapshots/72b7402a1ff562d16409f60d4f3bdf0e13279b5e/"
python inference_chat.py \
--model_path $model_path \
--instruction "请为AmazonBasics 25磅绿色壶铃写一篇吸引人的中文推广文案，要求内容热情有活力，突出产品的颜值、耐用性、使用舒适度和适用性，适合用于社交媒体发布，并搭配展示。文案中需包含相关话题标签，如#健身器材 #运动装备 #健康生活。" \
--input_image_path example_images/0_text.png \
--output_image_path outputs/output_mllm.png \
--image_guidance_scale 0.5 \
#--num_images_per_prompt 2