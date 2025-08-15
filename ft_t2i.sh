python inference.py \
  --model_path "/liymai24/hf_cache/hub/models--OmniGen2--OmniGen2/snapshots/72b7402a1ff562d16409f60d4f3bdf0e13279b5e/" \
  --num_inference_step 50 \
  --height 1024 \
  --width 1024 \
  --text_guidance_scale 4.0 \
  --instruction "请帮我生成一篇关于AmazonBasics微纤维枕头套的推广文案和组图，要求突出其清新天空蓝颜色、柔软透气的材质、易于清洗的特点，以及适合简约风格家居的搭配优势。文案语气要亲切自然，带有推荐和种草的感觉，适合发布在社交媒体平台，添加相关的话题标签。" \
  --output_image_path outputs/output_t2i_finetuned.png \
  --num_images_per_prompt 1 \
  --transformer_path experiments/checkpoint_saved/checkpoint-98000/transformer