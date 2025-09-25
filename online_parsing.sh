cd benchmark/evaluation
python LILAC_eval.py -full --shot 32 --example_size 3 --model deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
#python LILAC_eval.py -full --shot 64 --example_size 6 --model deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
#python LILAC_eval.py -full --shot 64 --example_size 6 --model Qwen/Qwen3-Coder-30B-A3B-Instruct
#python LILAC_eval.py -full --shot 64 --example_size 6 --model Qwen/Qwen3-8B

#python LILAC_eval.py -full --shot 64 --example_size 6 --model Qwen/Qwen2.5-Coder-7B-Instruct
#python LILAC_eval.py -full --shot 64 --example_size 6 --model deepseek-ai/DeepSeek-V3.1
#python LILAC_eval.py -full --shot 32 --example_size 3 --model Qwen/Qwen2.5-Coder-32B-Instruct
#python LILAC_eval.py -full --shot 32 --example_size 3 --model Qwen/Qwen2.5-Coder-7B-Instruct
# for a in 8 16 32 64 128
# do
#   for b in 3 8
#   do
#     python LLMTree_eval.py -full --shot $a --example_size $b --model gpt-3.5-turbo-0613
#     rm -rf ../../temp/*
#   done
# done

