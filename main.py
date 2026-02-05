# to do list using the terminal
from uuid import uuid4
from rich.console import Console
from rich.table import Table
from rich.text import Text

import inquirer
import rich
import typer
import json
import os

filename = "tasks.json"
app = typer.Typer()

color_map = {
    "Urgent": "bold red",
    "High": "orange3",
    "Medium": "khaki1",
    "Low": "chartreuse3",
}

@app.command()
def run():
    
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        with open(filename, 'w') as f:
            json.dump([], f)

    while True:
        options = inquirer.list_input('What would you like to do?', choices=[("Add task", "add"), ("View tasks", "view"), ("Mark as Done", "done"), ("Edit tasks", "edit"), ("Remove task", "remove"), "Exit"])
        
        os.system("cls")

        if options == "Exit":
            break

        elif options == "add":
            add_task()
            
        elif options == "view":
            view_tasks()

        elif options == "done":
            mark_as_done()
        
        elif options == "edit":
            edit_task()
        
        elif options == "remove":
            remove_task()

# function to load the tasks from json file
def add_task():
    try:
        task = None
        task_priority = None
        task_type = None
        
        while True:
            
            rich.print(f"\n[bold]Current Draft:[/bold] Task: {task} | Prio: {task_priority} | Type: {task_type}")
            choices = inquirer.list_input("Edit field:", choices=["Task", "Priority", "Type", "Save", ("<- Back", "back")])
            
            os.system("cls")
            rich.print(f"\n[bold]Current Draft:[/bold] Task: {task} | Prio: {task_priority} | Type: {task_type}")
            
            if choices == 'back':
                os.system("cls")
                return
            
            elif choices == 'Task':
                task = inquirer.text("Enter your task")
                os.system("cls")
            
            elif choices == 'Priority':
                task_priority = inquirer.list_input("Select Priority", choices=["Urgent", "High", "Medium", "Low"]),
                task_priority = task_priority[0]
                os.system("cls")
            
            elif choices == 'Type':
                task_type = inquirer.text("Enter task type")
                os.system("cls")
            
            elif choices == 'Save':
                if all([task, task_priority, task_type]):
                    os.system("cls")
                    break
                
                else:
                    rich.print("[red]⚠ All fields are required before saving![/red]")
            

    
        new_task = {
                "id": str(uuid4()),
                "task": task,
                "priority": task_priority,
                "task_type": task_type,
                "is_done": False,
            }
        
        with open(filename, 'r') as file:
            data = json.load(file)

        task_list = data if isinstance(data, list) else [data]
        
        
        with open(filename, 'w') as file:
            # add the new task to thejson
            task_list.append(new_task) 
            json.dump(task_list, file, indent=4)
            
        os.system('cls') # clear console output for better UX
        rich.print(f"[green]new task added:[/green] [bold yellow]{new_task["task"]} - {new_task["priority"]} - {new_task["task_type"]}[/bold yellow]")
        

    except Exception as e:
        rich.print(f'[red]:warning: An error occurred while adding a task: {e} :warning:[/red]')
    

# function to display all tasks
def view_tasks():
    try:
        with open(filename, 'r') as file:
                data = json.load(file)  # load the tasks
                
        options = inquirer.list_input("Select options", choices = ["All tasks",("Which priority", "priority"), ("Which type", "type"), ("<- Back", "back")])
        os.system("cls")

        if options == "All tasks":
            
            table = Table(title='Tasks', box=rich.box.ROUNDED, show_lines=True)
            
            table.add_column('Task', justify="center", style="bold cyan")
            table.add_column('Priority', justify="center", style="magenta")
            table.add_column('Type', justify="center", style="green")
            table.add_column('Status', justify="center", style="blue")
                        
            for task_dict in data:
                is_done = task_dict.get("is_done")
                
                # Define styles based on status
                task_style = "strike dim" if is_done else ""
                
                # Get the priority with color, and dim it if done
                prio_text = get_colors(task_dict["priority"])
                if is_done:
                    prio_text.style = "strike dim"

                done_status = "[bold green]DONE[/]" if is_done else "[bold red]PENDENT[/]"

                table.add_row(
                    Text(task_dict["task"], style=task_style),
                    prio_text,
                    Text(task_dict["task_type"], style=task_style),
                    done_status
                )
            
            console = Console()
            console.print(table)

        elif options == "priority":
            priority = inquirer.list_input("Select priority", choices = ["Urgent", "High","Medium", "Low"])
            
            table = Table(title='Tasks with priority '+priority, box=rich.box.ROUNDED, show_lines=True)
            
            table.add_column('Task', justify="center", style="cyan")
            table.add_column('Priority', justify="center", style="magenta")
            table.add_column('Type', justify="center", style="green")
            table.add_column('Status', justify="center", style="blue")
            
            filtered_fict = [dictionary for dictionary in data if dictionary["priority"] == priority]
            
            for task_dict in filtered_fict:
                is_done = task_dict.get("is_done")
                
                # Define styles based on status
                task_style = "strike dim" if is_done else ""
                
                # Get the priority with color, and dim it if done
                prio_text = get_colors(task_dict["priority"])
                if is_done:
                    prio_text.style = "strike dim"

                done_status = "[bold green]DONE[/]" if is_done else "[bold red]PENDENT[/]"

                table.add_row(
                    Text(task_dict["task"], style=task_style),
                    prio_text,
                    Text(task_dict["task_type"], style=task_style),
                    done_status
                )
            
            os.system("cls")
            console = Console()
            console.print(table)
    
        elif options == "type":
            # gets the existing types from the data
            types = set([dictionary["task_type"] for dictionary in data])
            
            type_input  = inquirer.list_input("Select type", choices = list(types))
            
            table  = Table(title = 'Tasks with type '+type_input, box=rich.box.ROUNDED, show_lines=True)
            
            table.add_column('Task', justify="center", style="cyan")
            table.add_column('Priority', justify="center", style="magenta")
            table.add_column('Type', justify="center", style="green")
            table.add_column('Status', justify="center", style="blue")
            
            filtered_fict = [dictionary for dictionary in data if dictionary["task_type"] == type_input]
            
            for task_dict in filtered_fict:
                is_done = task_dict.get("is_done")
                
                # Define styles based on status
                task_style = "strike dim" if is_done else ""
                
                # Get the priority with color, and dim it if done
                prio_text = get_colors(task_dict["priority"])
                if is_done:
                    prio_text.style = "strike dim"

                done_status = "[bold green]DONE[/]" if is_done else "[bold red]PENDENT[/]"

                table.add_row(
                    Text(task_dict["task"], style=task_style),
                    prio_text,
                    Text(task_dict["task_type"], style=task_style),
                    done_status
                )
            
            os.system("cls")
            console = Console()
            console.print(table)
        
        elif options == "back":
            os.system("cls")
        
    except FileNotFoundError:
        print("No existing tasks found.")
        return []


def mark_as_done():
    with open(filename, 'r') as file:
        data = json.load(file)
    
    def generate_choices(task_data):
        return [
            (f"[{'X' if d.get('is_done') else ' '}] {d['task']} - [{d['priority']}] - {d['task_type']}", d['id'])
            for d in task_data
        ] + [("Save and Exit", "Save"), ("<- Back", "back")]

    choices = generate_choices(data)

    while True:
        os.system("cls")
        task_choice = inquirer.list_input("Toggle tasks:", choices=choices)
        
        if task_choice == 'back':
            os.system("cls")
            return
        
        if task_choice == 'Save':
            
            break
        
        # Find the specific task and toggle it
        task_info = next(d for d in data if d['id'] == task_choice)
        task_info['is_done'] = not task_info.get('is_done', False)

        # Refresh the list labels so the user sees the change
        choices = generate_choices(data)
    
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    
    os.system('cls')
    rich.print("[bold green]Tasks updated and saved![/bold green]")

# function to add a task
def edit_task():
    try:
        with open(filename, 'r') as file:
            data = json.load(file)  # load the tasks
        
        choices = [
            (f"{d['task']} [{d['priority']}] {d['task_type']}", d['id'])
            for d in data
        ] + [("<- Back", "back")]
        
        # show all the tasks
        task_choice = inquirer.list_input('task', choices = choices)

        if task_choice == 'back':
            os.system("cls")
            return
        
        task_info = [d for d in data if d['id'] == task_choice]
        task_info = task_info[0] # get the first and only element from list
        
        os.system("cls")
        while True:
            rich.print(f"\n[bold]Current Draft:[/bold] Task: {task_info['task']} | Prio: {task_info['priority']} | Type: {task_info['task_type']}")

            edit_what = inquirer.list_input('What do you want to edit', choices = ['Task', 'Priority', 'Type', 'Done'])
            os.system("cls")
            
            rich.print(f"\n[bold]Current Draft:[/bold] Task: {task_info['task']} | Prio: {task_info['priority']} | Type: {task_info['task_type']}")
            
            if edit_what == 'Done':
                os.system("cls")
                break
            
            elif edit_what == 'Task':
                new_val = inquirer.text('New Task', default=task_info["task"])
                task_info['task'] = new_val # This updates it inside the 'data' list automatically!

            elif edit_what == 'Priority':
                new_val = inquirer.list_input('New Priority', choices=['Urgent', 'High', 'Medium', 'Low'], default=task_info["priority"])
                task_info['priority'] = new_val

            elif edit_what == 'Type':
                new_val = inquirer.text('New Task type', default=task_info["task_type"])
                task_info['task_type'] = new_val
            
            os.system('cls')
                        
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        
        os.system('cls')
        rich.print(f"\n[green]Task Edited Successfully![/green]\n[yellow]Task: {task_info['task']} | Prio: {task_info['priority']} | Type: {task_info['task_type']}[/yellow]")

        
            
    except Exception as e:
        print(f"Error occurred: {e}")


def remove_task():
    with open(filename, 'r') as file:
        data = json.load(file)
    
    choices = [
            (f"{d['task']} [{d['priority']}] {d['task_type']}", d['id'])
            for d in data
        ] + ["back to main menu"]
    
    choice = inquirer.list_input('Choose task', choices=choices)

    if choice == "back to main menu":
        os.system('cls')
        return

    task_info = [d for d in data if d['id'] == choice]
    task_info = task_info[0]
    
    os.system('cls')
    rich.print(f"[red]Remove this task?[/red]\n[yellow]{task_info['task']} | Prio: {task_info['priority']} | Type: {task_info['task_type']}[/yellow]")
    confirm = inquirer.confirm('Are you sure you want to remove this task?')
    if not confirm:
        os.system('cls')
        return
    
    data.remove(task_info)
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
        
    os.system('cls')
    rich.print(f'[green]Task [yellow]{task_info["task"]} - {task_info["priority"]} - {task_info["task_type"]}[/yellow] removed successfully[/green]')


def get_colors(prio, is_done=False):
    base_color = color_map.get(prio, "white")
    style = f"bold {base_color}"
    if is_done:
        style = "strike dim" # Overwrite color if task is finished
    return Text(prio, style=style)


if __name__ == "__main__":
    app()