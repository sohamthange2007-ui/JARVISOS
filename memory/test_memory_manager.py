from memory_manager import *

print("===== Testing Memory Manager =====")

# Profile
save_profile("college", "B.Sc Computer Science")
save_profile("city", "Ahilyanagar")

print("College:", get_profile("college"))
print("City:", get_profile("city"))

# Notes
add_note("Complete Jarvis OCR")
add_note("Build Advanced Memory")

print("\nNotes:")
print(get_notes())

# Tasks
add_task("Finish Stage 24")
add_task("Add Smart Search")

print("\nTasks:")
print(get_tasks())

# History
add_history("user", "Hello Jarvis")
add_history("jarvis", "Hello Soham!")

print("\nHistory:")
print(get_history())

print("\n✅ Memory Manager is working!")