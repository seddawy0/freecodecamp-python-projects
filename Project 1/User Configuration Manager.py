# 1st Project: Build a User Configuration Manager
# Project Link: https://www.freecodecamp.org/learn/python-v9/lab-user-configuration-manager/build-a-user-configuration-manager

test_settings = {'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}
def add_setting(settings_dict, new_setting):
    key, value = new_setting
    key_lower, value_lower = key.lower(), value.lower()
    if key_lower in settings_dict:
        return f"Setting '{key_lower}' already exists! Cannot add a new setting with this name."
    else:
        settings_dict[key_lower] = value_lower
        return f"Setting '{key_lower}' added with value '{value.lower()}' successfully!"

def update_setting(settings_dict, change_setting):
    key, value = change_setting
    key_lower, value_lower = key.lower(), value.lower()
    if key_lower in settings_dict:
        settings_dict[key_lower] = value_lower
        return f"Setting '{key_lower}' updated to '{value_lower}' successfully!"
    else:
        return f"Setting '{key_lower}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings_dict, delete_setting):
    key_lower = delete_setting.lower()
    if key_lower in settings_dict:
        settings_dict.pop(key_lower)
        return f"Setting '{key_lower}' deleted successfully!"
    else:
        return "Setting not found!"

def view_settings(settings_dict):
    if settings_dict:
        header = "Current User Settings:\n"
        return header + "\n".join(f"{k.capitalize()}: {v}" for k, v in settings_dict.items()) + "\n"
    else:
        return f"No settings available."