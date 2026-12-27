from rich.console import Console
from rich.panel import Panel
from rich.align import Align
import time
from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.completion import WordCompleter
import pyfiglet
from dotenv import load_dotenv, set_key
from pathlib import Path
import os
from openai import OpenAI, RateLimitError, APIError

ENV_PATH = Path(".env")
load_dotenv(ENV_PATH)
model = "nvidia/nemotron-3.5-super-vl:free" #standard free model
#create console object
console = Console()
app_title = pyfiglet.figlet_format("OPEN JARVIS", font="slant")
command_list = ["/help","/status","/clear","/exit","/Start JARVIS","/CJED","/config"]
completer = WordCompleter(command_list,ignore_case=True,sentence=True)
session = PromptSession(history=FileHistory(".openjarvis-history"),completer=completer,complete_while_typing=True)

jarvis_status_var = False
# print syntax: console.print("[color style]Your Text[/color style]")
# faded: [dim] [/dim]
# • Key rule: Always close your tags with [/] or [/color] so the color doesn't bleed into the rest of your text.
def open_jarvis():
    console.print(Panel.fit(
    Align.center(f"{app_title} \n [bold cyan]Simple CLI for OpenRouter (unaffiliated). '/config' - please enter API Key.[/bold cyan]"),
    title="v0.1.0",
    border_style="blue",
    padding=(1,2)  # (top/bottom padding, left/right padding)
    ))
def activate_jarvis():
    with console.status("[bold green] Activation Begun! [/bold green]", spinner="dots"):
        console.print("[dim]Creating Uplink...[/dim]")
    global jarvis_status_var
    jarvis_status_var=True
def jarvis_status():
    global jarvis_status_var
    if jarvis_status_var == True:
        return "JARVIS Active"
    else:
        return "JARVIS Inactive. Run '/Start JARVIS' to Activate."
def configure_api_key() -> OpenAI:
    console.print("[bold cyan]OpenRouter API Key Setup[/bold cyan]")
    new_key = session.prompt("Paste your API Key: ", is_password=True).strip()
    
    ENV_PATH.touch(exist_ok=True)
    set_key(str(ENV_PATH),"OPENROUTER_API_KEY",new_key)
    os.environ["OPENROUTER_API_KEY"] = new_key
    console.print("[green]✓ API key saved to .env![/green]")
    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=new_key)   
def prompt_jarvis(prompt, role="You are a helpful AI Assistant named JARVIS, created by Cathedral Development @ www.cd-us.site and cerule.me"):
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
        for chunk in response:
            delta = chunk.choices[0].delta.content
            if delta:
                console.print(f"[bold cyan]{delta}[/bold cyan]", end="")
    except RateLimitError:
        console.print("[bold yellow]Rate limit hit![/bold yellow] Free models have per-minute limits—wait a few seconds and try again.")
    print()
def main():
    open_jarvis()
    console.print("[bold red] Start JARVIS | Connect JARVIS to External Device | Edit JARVIS Config | Exit [/bold red] [dim] Case-Sensitive [/dim]")
    while True:
        try:
            user_input = session.prompt("> ")
            if not user_input.strip():
                continue
            
            if user_input == "/config" or user_input == "Edit JARVIS Config":
                console.print("[italic cyan] Change Model | Edit API Endpoint [/italic cyan] [dim] **WE ARE NOT RESPONSIBLE FOR YOUR API KEYS AND THEIR USE! WE ARE NOT AFFILIATED WITH OPENROUTER/OPENAI/ANTHROPIC, ETC | This Application is completely open source, you can see what is done with your api key in openjarvis/app.py **[/dim]")
                choice_new = session.prompt("Enter Choice: ")
                if choice_new == "Change Model":
                    global model
                    choice_model = session.prompt("Enter Model (Example: nvidia/nemotron-3.5-super-vl:free): ")
                    with console.status("[bold green]Working on it...[/bold green]",spinner="dots"):
                        model = choice_model       
                        time.sleep(2)
                        console.print(f"[green]✓ Model: {model}![/green]")      
            if user_input == "/exit" or user_input == "Exit":
                break
            elif user_input == "/clear":
                console.clear()
            elif user_input == "/help":
                console.print("")
            #using the model
            if user_input == "Start JARVIS" or user_input == "/Start JARVIS":
                with console.status("[bold green]Working on it...[/bold green]",spinner="dots"):
                    activate_jarvis()
                    time.sleep(2)
                console.print("[green]✓ JARVIS Active![/green]")
                console.print("[dim]To prompt JARVIS, enter '/prompt'!")
            if user_input == "/prompt":
                if jarvis_status_var == False:
                    console.print("[italic red]Use '/Start JARVIS' First![/italic red] [dim] This is an authentication method used to attempt to block bots from spamming the program. This can be disabled in the source code! [/dim]")
                else:
                    while True:
                        console.print(f"[bold green] Ready to Prompt Jarvis, using current config: model: {model}.")
                        prompt = session.prompt("Enter Prompt: ", is_password=False)
                        if prompt == "Exit" or prompt == "/exit" or prompt == "exit":
                            break
                        else:
                            prompt_jarvis(prompt)
            #status
            if user_input == "/status":
                console.print(f"[bold cyan]{jarvis_status()}")
        except KeyboardInterrupt:
            continue
        except EOFError:
            break
    
if __name__ == "__main__":
    main()