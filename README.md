**Welcome to openJARVIS, a projected created by me (cerule). **
Purposes:
- User friendly CLI for OpenRouter models, with a touch of fun (the JARVIS-ness)
- Editable config for running whatever model and endpoint you want, in case you don't like openrouter

Getting Started

- this is not an installer-based or executable program. It is heavily open source. 
I intentionally made it this way so that if you wanted to edit the code to fit you or your organization's needs, you could. I also made it this way because this program
stores API keys in an environment variable, which is secure, but I don't really want all that on a database I'm in charge of. 
The responsibility for your data is in your hands - I'm not responsible in any way.

So far, I have released v0.1.0, which has bugs and issues. Please report them to me, so I can fix them! 

Step 1. Download the folder and unzip it (if necessary).
Step 2. Open a terminal window and use the "cd" command to get into the folder.
Step 3. (Python must be installed first) run **pip install -r requirements.txt**
Step 4. Run **python app.py**
Step 5. Follow the prompts in the program, in case you need help, refer to this setup guide:

1. **/Start JARVIS**
2. **/prompt** Enter what you want to ask. I recommend starting with "Hello, JARVIS" in case the output is confusing to you.
3. Paste your API Key (Stored locally, on your machine).
4. JARVIS (using the nemotron free model) will respond.

Changing the model.

From the main menu, enter /config
1. **Enter the prompt given to open the change model prompt**
2. enter the route of your prompt. Example: nvidia/nemotron-3.5-super-vl:free
3. Enter
4. You are good to go!

**What's coming**
- full agent functionality (basically gpt skydive but open source)
- audio chat
- JARVIS HUD?
- and more!
  really depends on if I decide to continue this or not. God Bless!

**Some features are not yet integrated, such as updating the endpoint. Please use this program with Openrouter until the v0.1.1 release!**

Not affiliated with openai, openrouter, or any other AI company.

Website: www.cd-us.site
Developed by: cerule
