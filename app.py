from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich import box
from rich.layout import Layout
from rich.live import Live
from rich.text import Text
import time
from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.completion import WordCompleter
import pyfiglet
from ascii_magic import AsciiArt
from dotenv import load_dotenv, set_key
from pathlib import Path
import os
from openai import OpenAI, RateLimitError, APIError
from PIL import Image, ImageOps
ENV_PATH = Path(".env")
load_dotenv(ENV_PATH)
model = "nvidia/nemotron-3.5-super-vl:free" #standard free model
#create console object
console = Console()

app_title = pyfiglet.figlet_format("- - - - OPEN T.A.R.S - - - -", font="slant")



command_list = ["/help","/status","/clear","/exit","/Start TARS","/CJED","/config"]
completer = WordCompleter(command_list,ignore_case=True,sentence=True)
session = PromptSession(history=FileHistory(".openTARS-history"),completer=completer,complete_while_typing=True)

TARS_status_var = False
# print syntax: console.print("[color style]Your Text[/color style]")
# faded: [dim] [/dim]
# • Key rule: Always close your tags with [/] or [/color] so the color doesn't bleed into the rest of your text.
def open_TARS():
    console.print(Panel.fit(
    Align.center(f"{app_title} \n [bold cyan]Simple CLI for OpenRouter (unaffiliated). '/config' - please enter API Key.[/bold cyan]"),
    title="v0.1.0",
    border_style="blue",
    padding=(1,2)  # (top/bottom padding, left/right padding)
    ))
  
def activate_TARS():
    with console.status("[bold green] Activation Begun! [/bold green]", spinner="dots"):
        console.print("[dim]Creating Uplink...[/dim]")
    global TARS_status_var
    TARS_status_var=True
def TARS_status():
    global TARS_status_var
    if TARS_status_var == True:
        return "TARS Active"
    else:
        return "TARS Inactive. Run '/Start TARS' to Activate."
def configure_api_key() -> OpenAI:
    console.print("[bold cyan]OpenRouter API Key Setup[/bold cyan]")
    new_key = session.prompt("Paste your API Key: ", is_password=True).strip()
    
    ENV_PATH.touch(exist_ok=True)
    set_key(str(ENV_PATH),"OPENROUTER_API_KEY",new_key)
    os.environ["OPENROUTER_API_KEY"] = new_key
    console.print("[green]✓ API key saved to .env![/green]")
    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=new_key)   
def prompt_TARS(prompt, role="You are a helpful AI Assistant named TARS, created by Cathedral Development @ www.cd-us.site and cerule.me"):
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        client = configure_api_key()
    else:
        client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
    try:
        global model
        response = client.chat.completions.create(
            model=f"{model}",
            messages=[
                {"role":"system","content":f"{role}"},
                {"role":"user","content":f"{prompt}"},
            ], stream=True
        )
        
        response_list = []
        
        for chunk in response:
            delta = chunk.choices[0].delta.content
            if delta:
                response_list.append(f"{delta}")
        console.print(Panel.fit(Align.center(f"{"".join(response_list)}"), title="T.A.R.S",border_style="cyan",padding=(1,2)))
    except RateLimitError:
        console.print("[bold yellow]Rate limit hit![/bold yellow] Free models have per-minute limits—wait a few seconds and try again.")
    print()
def main():
    open_TARS()
    console.print("[bold bright_yellow] Start TARS | Connect TARS to External Device | Edit TARS Config | Exit [/bold bright_yellow] [dim] Case-Sensitive [/dim]")
    while True:
        try:
            user_input = session.prompt("> ")
            if not user_input.strip():
                continue
            
            if user_input == "/config" or user_input == "Edit TARS Config":
                console.print("[italic cyan] Change Model | Edit API Endpoint [/italic cyan] [dim] **WE ARE NOT RESPONSIBLE FOR YOUR API KEYS AND THEIR USE! WE ARE NOT AFFILIATED WITH OPENROUTER/OPENAI/ANTHROPIC, ETC | This Application is completely open source, you can see what is done with your api key in openTARS/app.py **[/dim]")
                choice_new = session.prompt("Enter Choice: ")
                if choice_new == "Change Model":
                    global model
                    choice_model = session.prompt("Enter Model (Example: nvidia/nemotron-3.5-super-vl:free): ")
                    with console.status("[bold green]Working on it...[/bold green]",spinner="dots"):
                        model = choice_model       
                        time.sleep(2)
                        console.print(f"[green]✓ Model: {model}![/green]")      
            if user_input == "/exit" or user_input == "Exit" or user_input == "exit":
                exit_title = pyfiglet.figlet_format("GOOD-BYE!", font="slant")
                console.print(f"[bold green]{exit_title}[/bold green]")
                console.print(f"[italic white]Thank you for using openTARS! www.cd-us.site[/italic white]")
                break
            elif user_input == "/clear":
                console.clear()
            elif user_input == "/help":
                console.print("")
            #using the model
            if user_input == "Start TARS" or user_input == "/Start TARS":
                with console.status("[bold green]Working on it...[/bold green]",spinner="dots"):
                    activate_TARS()
                    time.sleep(2)
                console.print("[green]✓ TARS Active![/green]")
                console.print("[dim]To prompt TARS, enter '/prompt'!")
            if user_input == "/prompt":
                if TARS_status_var == False:
                    console.print("[italic red]Use '/Start TARS' First![/italic red] [dim] This is an authentication method used to attempt to block bots from spamming the program. This can be disabled in the source code! [/dim]")
                else:
                    while True:
                        op_var = 1
                        if op_var == 1:
                            console.print(f"[bold green] Ready to Prompt TARS, using current config: model: {model}.")
                            op_var += 1
                        prompt = session.prompt("Enter Prompt: ", is_password=False)
                        if prompt == "Exit" or prompt == "/exit" or prompt == "exit":
                            exit_title = pyfiglet.figlet_format("MAIN MENU", font="slant")
                            console.print(f"[bold green]{exit_title}[/bold green]")
                            console.print("[bold white] Start TARS (Already Active) | Connect TARS to External Device | Edit TARS Config | Exit[/bold white]")
                            break
                        else:
                            prompt_TARS(prompt)
            #status
            if user_input == "/status":
                console.print(f"[bold cyan]{TARS_status()}")
        except KeyboardInterrupt:
            continue
        except EOFError:
            break
    
if __name__ == "__main__":
    main()