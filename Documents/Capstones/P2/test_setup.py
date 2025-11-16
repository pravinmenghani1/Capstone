# Test Setup File - Check if everything is working!
# This file helps you make sure all the tools are installed correctly

"""
🧪 SETUP TESTER

This file checks if your computer has all the tools needed to run the AI Design Generator.
Run this BEFORE trying to use the main program!
"""

import sys
print("🔍 Testing your setup...")
print("=" * 40)

# Test 1: Check Python version
print("\n1️⃣ Checking Python version...")
python_version = sys.version_info
print(f"   Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")

if python_version.major >= 3 and python_version.minor >= 8:
    print("   ✅ Python version is good!")
else:
    print("   ❌ Python version is too old. Please install Python 3.8 or newer.")

# Test 2: Check if required packages are installed
print("\n2️⃣ Checking required packages...")

required_packages = [
    ("gradio", "Creates the website interface"),
    ("openai", "Connects to OpenAI for image generation"),
    ("PIL", "Handles images (from Pillow package)"),
    ("requests", "Downloads images from internet"),
    ("numpy", "Helps with calculations"),
    ("matplotlib", "Creates charts and graphs")
]

missing_packages = []

for package_name, description in required_packages:
    try:
        if package_name == "PIL":
            # PIL is imported as PIL but installed as Pillow
            import PIL
            print(f"   ✅ {package_name} - {description}")
        else:
            __import__(package_name)
            print(f"   ✅ {package_name} - {description}")
    except ImportError:
        print(f"   ❌ {package_name} - {description} (NOT INSTALLED)")
        missing_packages.append(package_name if package_name != "PIL" else "Pillow")

# Test 3: Check if main program file exists
print("\n3️⃣ Checking if main program file exists...")
import os

main_file = "design_generator_demo.py"
if os.path.exists(main_file):
    print(f"   ✅ {main_file} found!")
else:
    print(f"   ❌ {main_file} not found in current directory")

# Test 4: Check if requirements file exists
print("\n4️⃣ Checking if requirements file exists...")
requirements_file = "requirements.txt"
if os.path.exists(requirements_file):
    print(f"   ✅ {requirements_file} found!")
else:
    print(f"   ❌ {requirements_file} not found in current directory")

# Test 5: Test basic functionality
print("\n5️⃣ Testing basic functionality...")

try:
    # Test if we can create a simple Gradio interface
    import gradio as gr
    
    def test_function(text):
        return f"Hello, {text}! The system is working."
    
    # Create a simple test interface (but don't launch it)
    test_interface = gr.Interface(
        fn=test_function,
        inputs="text",
        outputs="text",
        title="Test Interface"
    )
    print("   ✅ Gradio interface creation works!")
    
except Exception as e:
    print(f"   ❌ Error creating Gradio interface: {e}")

# Test 6: Check internet connection
print("\n6️⃣ Testing internet connection...")
try:
    import requests
    response = requests.get("https://www.google.com", timeout=5)
    if response.status_code == 200:
        print("   ✅ Internet connection is working!")
    else:
        print("   ⚠️ Internet connection might be slow")
except Exception as e:
    print(f"   ❌ Internet connection problem: {e}")

# Summary and recommendations
print("\n" + "=" * 40)
print("📋 SUMMARY:")

if missing_packages:
    print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
    print("\n🔧 To fix this, run:")
    print("   pip install -r requirements.txt")
    print("\n   Or install individually:")
    for package in missing_packages:
        print(f"   pip install {package}")
else:
    print("\n✅ All required packages are installed!")

print("\n💡 NEXT STEPS:")
print("1. Make sure you have an OpenAI API key")
print("2. Add your API key to design_generator_demo.py")
print("3. Run: python design_generator_demo.py")
print("4. Open your browser to the URL shown")

print("\n🎯 OPENAI API KEY SETUP:")
print("1. Go to: https://platform.openai.com/api-keys")
print("2. Create an account and get an API key")
print("3. Add credits to your account (this costs money!)")
print("4. Replace 'your-openai-api-key-here' in the main file")

# Test 7: Show current directory contents
print("\n7️⃣ Files in current directory:")
current_files = os.listdir(".")
python_files = [f for f in current_files if f.endswith('.py')]
other_files = [f for f in current_files if f.endswith(('.txt', '.md'))]

if python_files:
    print("   Python files:")
    for file in python_files:
        print(f"     📄 {file}")

if other_files:
    print("   Other project files:")
    for file in other_files:
        print(f"     📄 {file}")

print("\n🎉 Setup test complete!")
print("If you see mostly ✅ marks above, you're ready to go!")

# Optional: Create a simple demo to test Gradio
def create_test_demo():
    """
    Creates a simple test demo to make sure Gradio works
    """
    print("\n🧪 Creating test demo...")
    
    def greet(name):
        return f"Hello {name}! Your setup is working perfectly! 🎉"
    
    demo = gr.Interface(
        fn=greet,
        inputs=gr.Textbox(placeholder="Enter your name"),
        outputs="text",
        title="Setup Test Demo",
        description="If you can see this and it responds, your setup is working!"
    )
    
    return demo

# Ask user if they want to run a test demo
if __name__ == "__main__":
    print("\n" + "=" * 40)
    test_demo = input("Would you like to run a test demo? (y/n): ").lower()
    
    if test_demo == 'y':
        try:
            demo = create_test_demo()
            print("🚀 Starting test demo...")
            print("📝 If this works, your setup is ready!")
            demo.launch(share=False, server_port=7861)
        except Exception as e:
            print(f"❌ Test demo failed: {e}")
            print("Please check the errors above and fix them first.")
    else:
        print("👍 Test complete! Check the results above.")
        print("If everything looks good, you can run the main program!")
