class Character:
    def __init__(self, name:str, age:int, height:float, sex:str, location:str):
        self.name =name
        self.age = age
        self.height = height
        self.sex = sex
        self.location = location

    def __str__(self):
        return f"Our character is called {self.name} and lives in {self.location}" 

class Skill(Character):
    def __init__(self, name, age, height, sex, location, first_skill:str, second_skill:str, third_skill:str):
        super().__init__(name, age, height, sex, location)
        self.skills = [first_skill,second_skill, third_skill]

    def __str__(self):
        character_father_call = super().__str__()
        return f"{character_father_call}, our character has different skills: {', '.join(self.skills)}"
        

name_character = input("Enter the name of your character: ")
age_character = int(input("Enter the age of your character: "))
height_character = float(input("Enter the height of your character: "))
sex_character = input("Enter the sex of your character: ")
location_character = input("Enter the location of your character: ")
first_skill_character = input("Enter the skill one of your character: ")
second_skill_character = input("Enter the skill two of your character: ")
third_skill_character = input("Enter the skill three of your character: ")


SUPER_CHARACTER_ONE = Skill(name_character, age_character, height_character, sex_character, location_character, first_skill_character, second_skill_character, third_skill_character)
print(SUPER_CHARACTER_ONE)