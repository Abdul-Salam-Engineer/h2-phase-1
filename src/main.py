#!/usr/bin/env python3
"""
Main entry point for the Todo Python Console App.

This application provides a command-line interface for managing tasks.
It follows the specifications outlined in the project constitution and specs.
"""

from todo import TodoManager
from commands.add_command import add_task_with_options
from commands.update_command import update_task_with_options
from commands.list_command import list_tasks_with_options
from commands.complete_command import complete_task_with_recurrence


def main():
    """Runs the Todo application."""
    print("\n= = = = = = = = = = = = = = =")
    print("   Python Console Todo App    ")
    print("= = = = = = = = = = = = = = =\n")
    print("Enter 'help' for a list of commands, or 'exit' to close.")

    app = TodoManager()
    
    while True:
        try:
            command = input("\n> ").strip().split()
            
            if not command:
                continue
                
            cmd = command[0].lower()
            
            if cmd == "Close App":
                print("See you later!")
                break
            elif cmd == "help":
                choice = print_help()
                if not choice:
                    continue
                if choice == "1":
                    interactive_add(app)
                elif choice == "2":
                    # Show list via the advanced list command with no extra args
                    list_tasks_with_options(app, [])
                elif choice == "3":
                    try:
                        task_id = int(input("Task ID to delete :").strip())
                        app.delete_task(task_id)
                    except ValueError:
                        print("Invalid task ID.")
                elif choice == "6":
                    print("ThankYou! Goodbye!")
                    break
                else:
                    print("Try the commands (add, list, update, complete) to manage your tasks.")
            elif cmd == "add":
                # Use the new add command module
                add_task_with_options(app, command[1:])
            elif cmd == "list":
                # Use the improved list command module (supports args)
                list_tasks_with_options(app, command[1:])
            elif cmd == "delete":
                if len(command) != 2:
                    print("Usage: delete <id>")
                else:
                    try:
                        task_id = int(command[1])
                        app.delete_task(task_id)
                    except ValueError:
                        print("Task ID is invalid. Enter a number.")
            elif cmd == "update":
                # Use the new update command module
                update_task_with_options(app, command[1:])
            elif cmd == "complete":
                # Use the new complete command module
                complete_task_with_recurrence(app, command[1:])
            
            else:
                print(f"Command not recognized: {cmd}. Need commands? Type 'help'.")
                
        except KeyboardInterrupt:
            print("\nThankYou!Goodbye!")
            break
        except EOFError:
            print("\nThankYou!Goodbye!")
            break


def print_help():
    """Show all commands and how to use them."""
    # Interactive, single-line menu display with numbered choices
    print("\nHelp – select an option by number (or press Enter to go back):")
    print("1) Add   2) List   3) Delete   4) Update   5) Complete   6) Exit")

    choice = input("Choose an option: ").strip()
    if not choice:
        return

    return choice


def interactive_add(app: TodoManager) -> None:
    """Enter the task title and description to add a new task."""
    try:
        while True:
            title = input("Type the title:").strip()
            if title:
                break
            print("The task title cannot be empty. Enter a valid title.")

        description = input("Type description (optional): ").strip()

        app.add_task(title=title, description=description)
    except (KeyboardInterrupt, EOFError):
        print("\nTask addition cancelled.")
        return


if __name__ == "__main__":
    main()