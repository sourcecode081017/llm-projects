import ollama
import time

def benchmark_gemma():
    prompt = "Write a 300-word essay on the future of local AI models."
    
    start_time = time.time()
    response = ollama.generate(model='gemma3:12b-it-qat', prompt=prompt)
    end_time = time.time()
    
    duration = end_time - start_time
    tokens = response.get('eval_count', 0)
    tps = tokens / duration if duration > 0 else 0
    
    print(f"--- Performance Report ---")
    print(f"Total Tokens: {tokens}")
    print(f"Total Time: {duration:.2f} seconds")
    print(f"Tokens Per Second: {tps:.2f} t/s")

if __name__ == "__main__":
    benchmark_gemma()