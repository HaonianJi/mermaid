#!/usr/bin/env python3
"""
Script to generate Mermaid diagrams from captions using GPT-5 and Claude-4.5-Sonnet
"""
import json
import os
from pathlib import Path
from collections import defaultdict
from openai import OpenAI

# Initialize API clients
gpt_client = OpenAI(base_url="http://127.0.0.1:9995/v1", api_key="dummy")
claude_client = OpenAI(
    base_url="http://localhost:9950/v1", 
    api_key="v23V5vy_U_engbNXnLX2U7muf8exTnf9--jOUs3UaFM"
)

def load_captions(json_path):
    """Load captions from JSON file"""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_mermaid_code(caption, model_client, model_name):
    """Generate Mermaid code from caption using specified model"""
    system_prompt = """You are an expert at creating Mermaid diagrams. 
Given a technical caption describing an architecture or system, generate a clear and accurate Mermaid diagram code.
Only output the Mermaid code without any explanation or markdown code blocks.
Start directly with the diagram type (e.g., graph TD, flowchart LR, etc.)"""
    
    user_prompt = f"""Create a Mermaid diagram for the following technical description:

{caption}

Generate only the Mermaid code, no explanations."""

    try:
        if model_name == "gpt-5":
            response = gpt_client.chat.completions.create(
                model="gpt-5",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
        else:  # Claude
            response = claude_client.chat.completions.create(
                model="anthropic.claude-sonnet-4-5-20250929-v1:0",
                messages=[
                    {"role": "user", "content": f"{system_prompt}\n\n{user_prompt}"}
                ],
                temperature=0.7,
                max_tokens=2000
            )
        
        mermaid_code = response.choices[0].message.content.strip()
        
        # Clean up the mermaid code if it has markdown code blocks
        if mermaid_code.startswith("```mermaid"):
            mermaid_code = mermaid_code.replace("```mermaid", "").replace("```", "").strip()
        elif mermaid_code.startswith("```"):
            mermaid_code = mermaid_code.replace("```", "").strip()
            
        return mermaid_code
    except Exception as e:
        print(f"Error generating mermaid code with {model_name}: {e}")
        return None

def generate_filename(paper_pdf, counter):
    """Generate filename based on PDF name and counter"""
    base_name = paper_pdf.replace('.pdf', '')
    if counter == 1:
        return f"{base_name}.mmd"
    else:
        return f"{base_name}_{counter:02d}.mmd"

def main():
    # Load captions
    json_path = Path(__file__).parent / "caption.json"
    captions_data = load_captions(json_path)
    
    # Create output directories
    output_dir = Path(__file__).parent / "output"
    gpt_dir = output_dir / "gpt5"
    claude_dir = output_dir / "claude"
    
    for directory in [gpt_dir, claude_dir]:
        directory.mkdir(parents=True, exist_ok=True)
    
    # Track counters for each PDF
    pdf_counters = defaultdict(int)
    
    # Process each entry
    total = sum(len(entry['images']) for entry in captions_data)
    processed = 0
    
    for entry in captions_data:
        paper_pdf = entry['paper_pdf']
        
        for image_data in entry['images']:
            caption = image_data['caption']
            pdf_counters[paper_pdf] += 1
            counter = pdf_counters[paper_pdf]
            
            processed += 1
            print(f"\n[{processed}/{total}] Processing: {paper_pdf} (#{counter})")
            print(f"Caption: {caption[:100]}...")
            
            # Generate filename
            filename = generate_filename(paper_pdf, counter)
            
            # Generate with GPT-5
            print("  Generating with GPT-5...")
            gpt_mermaid = generate_mermaid_code(caption, gpt_client, "gpt-5")
            if gpt_mermaid:
                gpt_file = gpt_dir / filename
                with open(gpt_file, 'w', encoding='utf-8') as f:
                    f.write(gpt_mermaid)
                print(f"  ✓ Saved GPT-5 mermaid to {gpt_file}")
            
            # Generate with Claude
            print("  Generating with Claude-4.5-Sonnet...")
            claude_mermaid = generate_mermaid_code(caption, claude_client, "claude")
            if claude_mermaid:
                claude_file = claude_dir / filename
                with open(claude_file, 'w', encoding='utf-8') as f:
                    f.write(claude_mermaid)
                print(f"  ✓ Saved Claude mermaid to {claude_file}")
    
    print(f"\n✓ Complete! Processed {processed} captions.")
    print(f"  GPT-5 outputs: {gpt_dir}")
    print(f"  Claude outputs: {claude_dir}")

if __name__ == "__main__":
    main()
