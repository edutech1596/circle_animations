#!/usr/bin/env python3
"""
Test runner for Professional Circle Theorem Animations
Generates properly structured circle theorem videos with correct angles and complete line connections
"""

import subprocess
import os
import sys
import shutil

def run_manimgl_scene(scene_name, output_dir="videos/professional_circle_theorems"):
    """Run a specific ManimGL scene and save to output directory"""
    try:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Run manimgl command
        cmd = [
            "manimgl",
            "professional_circle_theorems.py",
            scene_name,
            "-w"  # Write to file
        ]
        
        print(f"🎬 Rendering {scene_name}...")
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            # Find the generated video file and move it to our output directory
            video_files = []
            for root, dirs, files in os.walk("."):
                for file in files:
                    if file.endswith('.mp4') and scene_name.lower() in file.lower():
                        video_files.append(os.path.join(root, file))
            
            if video_files:
                # Move the most recent video file
                latest_video = max(video_files, key=os.path.getctime)
                dest_path = os.path.join(output_dir, f"{scene_name}.mp4")
                shutil.move(latest_video, dest_path)
                print(f"✅ {scene_name} rendered successfully!")
                return True
            else:
                print(f"⚠️  {scene_name} rendered but video file not found")
                return False
        else:
            print(f"❌ {scene_name} failed: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {scene_name} timed out after 5 minutes")
        return False
    except Exception as e:
        print(f"💥 {scene_name} error: {str(e)}")
        return False

def main():
    """Run all professional circle theorem scenes"""
    
    # List of all professional circle theorem scenes
    circle_theorems = [
        "ProfessionalEqualChordsTheorem",
        "ProfessionalPerpendicularBisectsChord", 
        "ProfessionalInscribedAngleTheorem",
        "ProfessionalAnglesSameSegment",
        "ProfessionalThalesTheorem",
        "ProfessionalCyclicQuadrilateralOpposite",
        "ProfessionalTangentPerpendicularRadius",
        "ProfessionalEqualTangentsExternal",
        "ProfessionalAlternateSegmentTheorem",
        "ProfessionalPowerOfPointIntersecting"
    ]
    
    print("🎯 Professional Circle Theorem Animations for IIT-JEE Students")
    print("=" * 70)
    print("✨ Proper geometric representations with correct angles")
    print("📐 Complete line connections between all points")
    print("🎨 Professional visual clarity for student understanding")
    print("📚 Clear mathematical expressions and explanations")
    print("=" * 70)
    
    success_count = 0
    total_count = len(circle_theorems)
    
    for i, theorem in enumerate(circle_theorems, 1):
        print(f"\n[{i}/{total_count}] Rendering: {theorem}")
        
        if run_manimgl_scene(theorem):
            success_count += 1
        else:
            print(f"⚠️  Failed to render {theorem}")
    
    print("\n" + "=" * 70)
    print(f"🎉 Rendering Complete!")
    print(f"✅ Successfully rendered: {success_count}/{total_count} videos")
    print(f"📁 Videos saved in: videos/professional_circle_theorems/")
    
    if success_count < total_count:
        print(f"⚠️  {total_count - success_count} videos failed to render")
        return 1
    else:
        print("🎊 All professional circle theorem videos rendered successfully!")
        print("🌟 High-quality animations ready for IIT-JEE students!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
