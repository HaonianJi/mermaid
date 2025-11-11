#!/usr/bin/env python3
"""
Main pipeline script to generate and render Mermaid diagrams
"""
import asyncio
import sys
import subprocess
from pathlib import Path

def run_generation():
    """Run the Mermaid code generation"""
    print("="*60)
    print("STEP 1: Generating Mermaid code with GPT-5 and Claude...")
    print("="*60)
    
    result = subprocess.run([sys.executable, "generate_mermaid.py"], cwd=Path(__file__).parent)
    
    if result.returncode != 0:
        print("\n✗ Generation failed!")
        return False
    
    return True

async def run_rendering():
    """Run the Mermaid rendering"""
    print("\n" + "="*60)
    print("STEP 2: Rendering Mermaid diagrams to PNG images...")
    print("="*60)
    
    # Import and run the rendering module
    import render_mermaid
    await render_mermaid.main()
    
    return True

async def main():
    """Main pipeline"""
    print("\n🚀 Starting Mermaid Diagram Generation Pipeline\n")
    
    # Step 1: Generate Mermaid code
    if not run_generation():
        print("\n❌ Pipeline failed at generation step")
        return
    
    # Step 2: Render diagrams
    try:
        await run_rendering()
    except Exception as e:
        print(f"\n✗ Rendering failed: {e}")
        return
    
    print("\n" + "="*60)
    print("✅ PIPELINE COMPLETE!")
    print("="*60)
    print("\nOutput directories:")
    output_dir = Path(__file__).parent / "output"
    print(f"  - Mermaid code (GPT-5):   {output_dir / 'gpt5'}")
    print(f"  - Mermaid code (Claude):  {output_dir / 'claude'}")
    print(f"  - Images (GPT-5):         {output_dir / 'images_gpt5'}")
    print(f"  - Images (Claude):        {output_dir / 'images_claude'}")
    print()

if __name__ == "__main__":
    asyncio.run(main())
