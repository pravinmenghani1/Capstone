# Design Generator Demo using OpenAI and Gradio
# This is a simple program that creates pictures from words!

# First, we need to import the tools we'll use
# Think of importing like getting tools from a toolbox
import gradio as gr  # This helps us make a website interface
import openai  # This helps us talk to OpenAI to make pictures
import requests  # This helps us download pictures from the internet
from PIL import Image  # This helps us work with pictures
import io  # This helps us handle data
import os  # This helps us work with computer files

# Set up OpenAI (this is like giving OpenAI your ID card)
# You need to get your own API key from OpenAI website
openai.api_key = os.getenv("OPENAI_API_KEY") or "your-openai-api-key-here"  # Replace with your real key

def create_design_from_text(text_prompt, image_size="1024x1024"):
    """
    This function takes words and turns them into a picture!
    
    How it works:
    1. We give it some words (like "a red car")
    2. It asks OpenAI to make a picture of those words
    3. It gives us back the picture
    
    Parameters (inputs):
    - text_prompt: The words that describe what picture we want
    - image_size: How big we want the picture (like small, medium, big)
    """
    
    try:
        # Step 1: Ask OpenAI to create an image
        print(f"Creating image for: {text_prompt}")
        
        # This is like sending a letter to OpenAI asking for a picture
        response = openai.Image.create(
            prompt=text_prompt,  # What we want in the picture
            n=1,  # How many pictures we want (just 1)
            size=image_size  # How big the picture should be
        )
        
        # Step 2: Get the picture from OpenAI's response
        # OpenAI sends us a web address where our picture is stored
        image_url = response['data'][0]['url']
        
        # Step 3: Download the picture from that web address
        # This is like going to a website and saving a picture
        image_response = requests.get(image_url)
        
        # Step 4: Convert the downloaded data into a picture we can show
        image = Image.open(io.BytesIO(image_response.content))
        
        # Step 5: Return the picture and a success message
        return image, f"✅ Success! Created image for: '{text_prompt}'"
        
    except Exception as error:
        # If something goes wrong, tell the user what happened
        error_message = f"❌ Oops! Something went wrong: {str(error)}"
        print(error_message)
        
        # Return a blank image and error message
        blank_image = Image.new('RGB', (512, 512), color='white')
        return blank_image, error_message

def create_marketing_design(campaign_type, brand_name, main_message, color_scheme):
    """
    This function creates marketing designs for businesses!
    
    It's like having a professional designer who creates ads for companies.
    
    Parameters (inputs):
    - campaign_type: What kind of ad (social media, poster, etc.)
    - brand_name: The company's name
    - main_message: What the ad should say
    - color_scheme: What colors to use
    """
    
    # Create a detailed description for the AI
    # This is like giving very specific instructions to an artist
    detailed_prompt = f"""
    Create a professional {campaign_type} design for {brand_name}.
    
    Design requirements:
    - Main message: "{main_message}"
    - Color scheme: {color_scheme}
    - Style: Modern, clean, and eye-catching
    - Include space for text and branding
    - Professional marketing quality
    - Suitable for digital use
    """
    
    # Use our image creation function
    return create_design_from_text(detailed_prompt)

def create_social_media_post(platform, content_theme, mood, target_audience):
    """
    This function creates pictures for social media posts!
    
    It's like having an artist create the perfect picture for your Instagram or Facebook post.
    
    Parameters (inputs):
    - platform: Which social media (Instagram, Facebook, etc.)
    - content_theme: What the post is about
    - mood: How the picture should feel (happy, serious, etc.)
    - target_audience: Who will see this post
    """
    
    # Create a description that's perfect for social media
    social_prompt = f"""
    Create a {mood} {platform} post image about {content_theme}.
    
    Requirements:
    - Perfect for {platform} format
    - Appeals to {target_audience}
    - {mood} mood and feeling
    - High engagement potential
    - Visually striking and shareable
    - Modern social media aesthetic
    """
    
    # Create the image
    return create_design_from_text(social_prompt)

# Create the website interface using Gradio
# This is like building a simple website with buttons and text boxes

def create_interface():
    """
    This function creates the website interface where users can interact with our program.
    It's like building a simple website with forms and buttons.
    """
    
    # Create the main interface with tabs (like different pages)
    with gr.Blocks(title="AI Design Generator", theme=gr.themes.Soft()) as interface:
        
        # Add a title and description
        gr.Markdown("""
        # 🎨 AI Design Generator
        ### Create Amazing Designs with Just Words!
        
        This tool uses artificial intelligence to create professional designs from your text descriptions.
        Just type what you want, and watch the magic happen! ✨
        """)
        
        # Create different tabs for different types of designs
        with gr.Tabs():
            
            # Tab 1: Simple Design Creator
            with gr.TabItem("🖼️ Simple Design Creator"):
                gr.Markdown("### Describe any design you want and we'll create it!")
                
                with gr.Row():
                    with gr.Column():
                        # Input box for user to type their description
                        simple_prompt = gr.Textbox(
                            label="Describe your design",
                            placeholder="Example: A modern logo for a coffee shop with warm colors",
                            lines=3
                        )
                        
                        # Dropdown for image size
                        simple_size = gr.Dropdown(
                            choices=["1024x1024", "1024x1792", "1792x1024"],
                            value="1024x1024",
                            label="Image Size"
                        )
                        
                        # Button to create the design
                        simple_button = gr.Button("🎨 Create Design", variant="primary")
                    
                    with gr.Column():
                        # Place to show the created image
                        simple_output_image = gr.Image(label="Your Design")
                        # Place to show status messages
                        simple_output_text = gr.Textbox(label="Status", interactive=False)
                
                # Connect the button to our function
                simple_button.click(
                    fn=create_design_from_text,
                    inputs=[simple_prompt, simple_size],
                    outputs=[simple_output_image, simple_output_text]
                )
            
            # Tab 2: Marketing Campaign Designer
            with gr.TabItem("📢 Marketing Campaign Designer"):
                gr.Markdown("### Create professional marketing materials for your business!")
                
                with gr.Row():
                    with gr.Column():
                        # Input fields for marketing design
                        campaign_type = gr.Dropdown(
                            choices=[
                                "Social Media Ad", 
                                "Website Banner", 
                                "Poster", 
                                "Flyer", 
                                "Business Card Design",
                                "Email Header"
                            ],
                            label="Campaign Type",
                            value="Social Media Ad"
                        )
                        
                        brand_name = gr.Textbox(
                            label="Brand/Company Name",
                            placeholder="Example: Netflix, Coca-Cola, etc."
                        )
                        
                        main_message = gr.Textbox(
                            label="Main Message",
                            placeholder="Example: New Movie Coming Soon!",
                            lines=2
                        )
                        
                        color_scheme = gr.Dropdown(
                            choices=[
                                "Red and Black (Bold)",
                                "Blue and White (Professional)", 
                                "Green and Gold (Luxury)",
                                "Purple and Silver (Creative)",
                                "Orange and Blue (Energetic)",
                                "Black and Gold (Premium)"
                            ],
                            label="Color Scheme",
                            value="Red and Black (Bold)"
                        )
                        
                        marketing_button = gr.Button("🚀 Create Marketing Design", variant="primary")
                    
                    with gr.Column():
                        marketing_output_image = gr.Image(label="Your Marketing Design")
                        marketing_output_text = gr.Textbox(label="Status", interactive=False)
                
                # Connect the button to our marketing function
                marketing_button.click(
                    fn=create_marketing_design,
                    inputs=[campaign_type, brand_name, main_message, color_scheme],
                    outputs=[marketing_output_image, marketing_output_text]
                )
            
            # Tab 3: Social Media Post Creator
            with gr.TabItem("📱 Social Media Post Creator"):
                gr.Markdown("### Create engaging images for your social media posts!")
                
                with gr.Row():
                    with gr.Column():
                        platform = gr.Dropdown(
                            choices=["Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok"],
                            label="Social Media Platform",
                            value="Instagram"
                        )
                        
                        content_theme = gr.Textbox(
                            label="What's your post about?",
                            placeholder="Example: Weekend vibes, New product launch, etc.",
                            lines=2
                        )
                        
                        mood = gr.Dropdown(
                            choices=[
                                "Happy and Fun",
                                "Professional and Clean", 
                                "Mysterious and Dark",
                                "Bright and Colorful",
                                "Calm and Peaceful",
                                "Exciting and Dynamic"
                            ],
                            label="Mood/Feeling",
                            value="Happy and Fun"
                        )
                        
                        target_audience = gr.Dropdown(
                            choices=[
                                "Young Adults (18-25)",
                                "Professionals (25-40)", 
                                "Families",
                                "Teenagers",
                                "Business Owners",
                                "General Audience"
                            ],
                            label="Target Audience",
                            value="Young Adults (18-25)"
                        )
                        
                        social_button = gr.Button("📸 Create Social Media Image", variant="primary")
                    
                    with gr.Column():
                        social_output_image = gr.Image(label="Your Social Media Image")
                        social_output_text = gr.Textbox(label="Status", interactive=False)
                
                # Connect the button to our social media function
                social_button.click(
                    fn=create_social_media_post,
                    inputs=[platform, content_theme, mood, target_audience],
                    outputs=[social_output_image, social_output_text]
                )
        
        # Add some helpful information at the bottom
        gr.Markdown("""
        ---
        ### 💡 Tips for Better Results:
        - Be specific in your descriptions (colors, style, mood)
        - Mention the purpose of your design
        - Include details about your target audience
        - Try different styles to see what works best
        
        ### 🔧 How It Works:
        1. **You type** what design you want
        2. **AI understands** your description  
        3. **OpenAI creates** the image
        4. **You get** your custom design!
        
        *Note: You need a valid OpenAI API key for this to work.*
        """)
    
    return interface

# Main function to run everything
def main():
    """
    This is the main function that starts our program.
    It's like the "start" button for our entire application.
    """
    
    print("🚀 Starting AI Design Generator...")
    print("📝 Make sure you have your OpenAI API key set up!")
    
    # Create the interface
    interface = create_interface()
    
    # Launch the website
    # This makes our program available as a website that people can visit
    interface.launch(
        share=True,  # This creates a public link others can use
        server_name="0.0.0.0",  # This makes it accessible from other computers
        server_port=7860  # This is the "door number" for our website
    )

# This runs our program when we start the file
if __name__ == "__main__":
    main()
