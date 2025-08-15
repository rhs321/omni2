# !/bin/bash
SHELL_FOLDER=$(cd "$(dirname "$0")";pwd)
cd $SHELL_FOLDER

model_path="/liymai24/hf_cache/hub/models--OmniGen2--OmniGen2/snapshots/72b7402a1ff562d16409f60d4f3bdf0e13279b5e/"
python inference.py \
--model_path $model_path \
--num_inference_step 50 \
--text_guidance_scale 5.0 \
--image_guidance_scale 2.0 \
--instruction "帮我根据上传的{小熊}产品图，为{小熊}生成一份展示图片，背景中{小熊}放置在别致的大理石地板上，柔和的窗光，极简风格，产品摄影" \
--input_image_path example_images/02.jpg \
--output_image_path outputs/output_edit.png \
--num_images_per_prompt 3