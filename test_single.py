#!/usr/bin/env python3
"""
Test script to verify the pipeline with a single caption
"""
import asyncio
from pathlib import Path
from generate_mermaid import generate_mermaid_code, gpt_client, claude_client
from render_mermaid import render_mermaid_to_png

async def test_single():
    """Test with a single caption"""
    test_caption = """Illustration of the Conformer block architecture. The block consists of two feed-forward modules with half-step residual connections sandwiching a multi-head self-attention block and a convolution block. This structure enables the model to effectively capture both global and local dependencies in the input sequence."""
    
    print("Testing Mermaid generation and rendering pipeline")
    print("="*60)
    
    # Create test output directory
    output_dir = Path(__file__).parent / "test_output"
    output_dir.mkdir(exist_ok=True)
    
    # Test GPT-5
    print("\n1. Testing GPT-5...")
    gpt_mermaid = generate_mermaid_code(test_caption, gpt_client, "gpt-5")
    if gpt_mermaid:
        print("✓ GPT-5 generated Mermaid code:")
        print(gpt_mermaid[:200] + "..." if len(gpt_mermaid) > 200 else gpt_mermaid)
        
        # Save and render
        gpt_mmd_file = output_dir / "test_gpt5.mmd"
        gpt_png_file = output_dir / "test_gpt5.png"
        
        with open(gpt_mmd_file, 'w') as f:
            f.write(gpt_mermaid)
        print(f"✓ Saved to {gpt_mmd_file}")
        
        print("  Rendering to PNG...")
        await render_mermaid_to_png(gpt_mermaid, gpt_png_file)
        print(f"✓ Rendered to {gpt_png_file}")
    else:
        print("✗ GPT-5 generation failed")
    
    # Test Claude
    print("\n2. Testing Claude-4.5-Sonnet...")
    claude_mermaid = generate_mermaid_code(test_caption, claude_client, "claude")
    if claude_mermaid:
        print("✓ Claude generated Mermaid code:")
        print(claude_mermaid[:200] + "..." if len(claude_mermaid) > 200 else claude_mermaid)
        
        # Save and render
        claude_mmd_file = output_dir / "test_claude.mmd"
        claude_png_file = output_dir / "test_claude.png"
        
        with open(claude_mmd_file, 'w') as f:
            f.write(claude_mermaid)
        print(f"✓ Saved to {claude_mmd_file}")
        
        print("  Rendering to PNG...")
        await render_mermaid_to_png(claude_mermaid, claude_png_file)
        print(f"✓ Rendered to {claude_png_file}")
    else:
        print("✗ Claude generation failed")
    
    print("\n" + "="*60)
    print("✅ Test complete! Check test_output/ directory for results.")

if __name__ == "__main__":
    asyncio.run(test_single())
