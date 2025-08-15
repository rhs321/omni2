# !/bin/bash
SHELL_FOLDER=$(cd "$(dirname "$0")";pwd)
cd $SHELL_FOLDER

model_path="/liymai24/hf_cache/hub/models--OmniGen2--OmniGen2/snapshots/72b7402a1ff562d16409f60d4f3bdf0e13279b5e/"
python inference.py \
--model_path $model_path \
--num_inference_step 50 \
--height 1024 \
--width 1024 \
--text_guidance_scale 4.0 \
--instruction "请介绍一下一款暗黑系Solimo的手机壳，重点介绍其外观设计和内涵，并配文配图展示说明。" \
--output_image_path outputs/output_t2i.png \
--num_images_per_prompt 2